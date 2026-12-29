"""HTTP/CLI/custom solutions. Agent protocols are adapted, not assumed universal."""
from copy import deepcopy
import json
import os
import re
import secrets
import subprocess
import time
from urllib import error, parse, request

from .models import Response
from .transport import json_text


class _NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _response_ids(headers, body, trace_header=None):
    headers = {key.lower(): value for key, value in headers.items()}

    def first(*values):
        return next((v.strip() for v in values if isinstance(v, str) and v.strip()), None)

    trace_id = first(headers.get(trace_header.lower()) if trace_header else None,
                     headers.get("eagleeye-traceid"), headers.get("traceid"), headers.get("x-trace-id"),
                     body.get("traceId"), body.get("trace_id"), body.get("TraceId"))
    session_id = first(headers.get("x-session-id"), headers.get("sessionid"),
                       body.get("sessionId"), body.get("session_id"), body.get("SessionId"))
    return trace_id, session_id


def default_response_parser(body, headers):
    """Small default adapter. Use response_parser for the actual Agent protocol.

    In SSE mode reply MUST be a delta, not cumulative text. Only nonempty reply
    counts toward client-observed Agent TTFT; metadata/reasoning events do not.
    """
    data = body if isinstance(body, dict) else {}
    reply = body if isinstance(body, str) else None
    for key in ("reply", "answer", "output", "content", "text"):
        if isinstance(data.get(key), str):
            reply = data[key]
            break
    if isinstance(data.get("delta"), str):
        reply = data["delta"]
    choices = data.get("choices") or []
    if isinstance(choices, list) and choices and isinstance(choices[0], dict):
        delta = choices[0].get("delta") or choices[0].get("message") or {}
        if isinstance(delta, dict):
            reply = delta.get("content")
    if not isinstance(reply, str):
        reply = None
    trace_id, session_id = _response_ids(headers, data)
    return Response(body, reply=reply, session_id=session_id, trace_id=trace_id, usage=data.get("usage"))


def _set_traceparent(headers):
    parent = re.fullmatch(r"00-([0-9a-f]{32})-([0-9a-f]{16})-[0-9a-f]{2}", headers.get("traceparent", ""))
    if parent and int(parent[1], 16) and int(parent[2], 16):
        return parent[1]
    trace_id = secrets.token_hex(16)
    headers.pop("tracestate", None)
    headers["traceparent"] = f"00-{trace_id}-{secrets.token_hex(8)}-01"
    return trace_id


class HTTPAgent:
    """HTTP client for agents that return regular responses or server-sent events."""

    def __init__(self, url, *, headers=None, timeout=300.0, response_parser=default_response_parser,
                 chunk_extractor=None):
        parts = parse.urlsplit(url)
        if timeout <= 0 or parts.scheme not in {"http", "https"} or not parts.netloc:
            raise ValueError("HTTP(S) URL and positive timeout are required")
        self.url, self.headers, self.timeout = url, dict(headers or {}), timeout
        self.response_parser = response_parser
        self.chunk_extractor = chunk_extractor

    def call(self, body, *, method="POST", raw=False, retries=0, trace_header=None):
        """Send one request and parse the response, including any trace and session IDs."""
        headers = {str(k).lower(): str(v) for k, v in self.headers.items()
                   if k is not None and v is not None and str(k).lower() not in
                   {"connection", "content-length", "host", "upgrade"}}
        if raw:
            payload = body if isinstance(body, bytes) else str(body).encode()
        elif body is not None:
            headers.setdefault("content-type", "application/json")
            payload = json_text(body).encode("utf-8")
        else:
            payload = None
        request_trace = _set_traceparent(headers)
        req = request.Request(self.url, data=payload, headers=headers, method=method)
        opener = request.build_opener(_NoRedirect())
        for attempt in range(max(0, retries) + 1):
            started = time.perf_counter()
            try:
                http = opener.open(req, timeout=self.timeout)
                break
            except error.HTTPError as exc:
                failure = RuntimeError(f"Agent HTTP {exc.code}")
                trace, failure.session_id = _response_ids(exc.headers or {}, {}, trace_header)
                failure.trace_id = trace or request_trace
                exc.close()
                raise failure from None
            except OSError as exc:
                if attempt >= retries:
                    failure = RuntimeError(f"Agent connection failed ({type(exc).__name__})")
                    failure.trace_id = request_trace
                    raise failure from None
                time.sleep(0.5 * (attempt + 1))

        # Once the Agent has responded, parsing errors must not repeat the request.
        with http:
            trace, session = _response_ids(http.headers, {}, trace_header)
            try:
                result = self._read_response(http, started)
            except Exception as exc:
                exc.trace_id = trace or getattr(exc, "trace_id", None) or request_trace
                exc.session_id = session or getattr(exc, "session_id", None)
                raise
            result.trace_id = trace or result.trace_id or request_trace
            result.session_id = session or result.session_id
            return result

    def _parse(self, payload, headers, trace=None, session=None):
        try:
            return self.response_parser(payload, headers)
        except Exception as exc:
            # A stream may have sent its IDs in an earlier event.
            body_trace, body_session = _response_ids({}, payload if isinstance(payload, dict) else {})
            exc.trace_id = trace or body_trace
            exc.session_id = session or body_session
            raise

    def _read_response(self, http, started):
        headers = dict(http.headers)
        if "text/event-stream" in http.headers.get("Content-Type", "").lower():
            lines = (line for chunk in http
                     for line in chunk.decode("utf-8", errors="replace").splitlines())
            return self._parse_sse(lines, headers, started)

        raw = http.read().decode("utf-8", errors="replace")
        if raw.lstrip().startswith("data:"):
            return self._parse_sse(raw.splitlines(), headers, None)
        try:
            payload = json.loads(raw)
        except ValueError:
            payload = raw
        result = self._parse(payload, headers)
        result.ttft = None
        return result

    def _parse_sse(self, lines, headers, started):
        """Parse each SSE data line, optionally extracting a value from JSON chunks.

        Reply/usage adapters remain separate from stored output. TTFT is measured
        only on a live stream and an identified reply delta, never on metadata.
        """
        outputs, replies = [], []
        result = Response("")
        for line in lines:
            stripped = line.strip()
            if not stripped.startswith("data:"):
                continue
            event = stripped[5:].strip()
            if not event or event == "[DONE]":
                continue
            arrived = time.perf_counter() if started is not None else None
            try:
                payload = json.loads(event)
                valid_json = True
            except ValueError:
                payload = event
                valid_json = False
            # Each hook owns its input, including when a custom parser mutates the JSON object.
            parser_payload = deepcopy(payload) if self.chunk_extractor is not None else payload
            part = self._parse(parser_payload, headers, result.trace_id, result.session_id)
            piece, reply = event, part.reply
            if self.chunk_extractor is not None:
                # Fall back to the original payload if JSON parsing
                # or extraction raises. That fallback does not identify a token.
                reply = None
                if valid_json:
                    try:
                        extracted = self.chunk_extractor(payload)
                    except Exception:
                        pass
                    else:
                        piece = str(extracted) if extracted else ""
                        reply = piece or None
            if reply and result.ttft is None and arrived is not None:
                result.ttft = arrived - started
            outputs.append(piece)
            if reply:
                replies.append(reply)
            result.session_id = result.session_id or part.session_id
            result.trace_id = result.trace_id or part.trace_id
            result.usage.update(part.usage)
        result.output = "".join(outputs)
        result.reply = "".join(replies)
        return result


def http_solution_with(url, *, method="POST", headers=None, json_body=None, data=None, params=None,
                       body_builder=None, timeout=300.0, chunk_extractor=None, transport_retries=2,
                       trace_id_response_header=None, response_parser=default_response_parser):
    """Build an HTTP solution with a fixed request body or a body_builder for each task."""
    method = (method or "POST").upper()
    if method not in {"GET", "HEAD", "OPTIONS", "DELETE", "PUT", "POST", "PATCH"}:
        raise ValueError(f"Unsupported HTTP method: {method}")
    if data is not None and (json_body is not None or body_builder is not None):
        raise ValueError("data cannot be combined with json_body or body_builder")
    if params:
        parts = parse.urlsplit(url)
        query = "&".join(filter(None, (parts.query, parse.urlencode(params, doseq=True))))
        url = parse.urlunsplit(parts._replace(query=query))
    agent = HTTPAgent(url, headers=headers, timeout=timeout, response_parser=response_parser,
                      chunk_extractor=chunk_extractor)
    retry_count = transport_retries if method in {"GET", "HEAD", "OPTIONS", "DELETE", "PUT"} else 0

    def solution(task):
        body = body_builder(task) if body_builder else (data if data is not None else json_body)
        task.record_input(body.decode("utf-8", errors="replace") if isinstance(body, bytes) else body)
        return agent.call(body, method=method, raw=data is not None, retries=retry_count,
                          trace_header=trace_id_response_header)
    return solution


def command_solution_with(command, *, timeout=60.0, cwd=None):
    """Log dataset.input by default. A command builder can record its rendered prompt with task.record_input()."""
    def solution(task):
        if task.experiment_input is None:
            task.record_input(task.input.get("input"))
        args = command(task) if callable(command) else command
        if isinstance(args, (str, bytes)) or not args:
            raise ValueError("command must be a nonempty argv list; shell execution is disabled")
        argv = [os.fsdecode(arg) for arg in args]
        task.local_meta["command"] = argv
        result = subprocess.run(argv, cwd=cwd, timeout=timeout, capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(f"Command exited with code {result.returncode}")
        return Response({"stdout": result.stdout, "stderr": result.stderr}, reply=result.stdout)
    return solution
