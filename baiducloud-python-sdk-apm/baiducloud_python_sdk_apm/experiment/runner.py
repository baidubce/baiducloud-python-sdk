"""Offline execution, durable results and run lifecycle reports."""
import asyncio
import inspect
import json
import logging
import os
import subprocess
import time
import uuid
from calendar import timegm
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, as_completed, wait
from copy import deepcopy
from dataclasses import asdict
from datetime import datetime
from itertools import islice
from pathlib import Path

from .clients import APMClient, BLSWriter
from .config import ExperimentConfig
from .models import DATASET_FIELDS, Response, RunSummary, Task, _result_text
from .transport import SDKError, json_text


class RunError(SDKError):
    """Raised when APM does not acknowledge the final run state."""

    def __init__(self, summary):
        self.summary = summary
        super().__init__(f"Failed to report experiment {summary.run_id} state {summary.state}. "
                         f"See {summary.result_dir} for details.")


def save_json(path, value):
    """Atomic replace, private permissions, and fsync before cloud submission."""
    temp = path.with_name(path.name + ".tmp-" + uuid.uuid4().hex)
    try:
        with os.fdopen(os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as file:
            file.write(json_text(value).encode("utf-8"))
            file.flush()
            os.fsync(file.fileno())
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


async def _await_solution(result):
    # asyncio.run on Python 3.9–3.13 requires a coroutine, even for other awaitables.
    return await result


def _dataset_timestamp_ms(timestamp):
    """Convert the record's UTC creation time to Unix milliseconds, or zero when unavailable."""
    if not timestamp:
        return 0
    try:
        created = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    except ValueError:
        return 0
    return timegm(created.utctimetuple()) * 1000 + created.microsecond // 1000


def _execute(row, solution, run_id, config, dataset_id):
    # Keep the dataset columns intact even if a solution mutates nested values.
    task = Task(row.id, deepcopy(row.data))
    result_id = "result-" + str(uuid.uuid5(uuid.NAMESPACE_URL, json.dumps(
        [run_id, config.experiment_name, task.id], ensure_ascii=False)))
    result = {"experimentResultId": result_id, "experimentRunId": run_id,
              "experimentStrategyId": config.experiment_strategy_id, "datasetId": dataset_id,
              "experimentRunName": config.experiment_name, "datasetRecordId": task.id,
              "datasetRecordCreatedTimestamp": _dataset_timestamp_ms(row.timestamp),
              "beginTimestamp": time.time_ns() // 1000000}
    result.update({f"dataset.{key}": row.data.get(key) for key in DATASET_FIELDS})
    meta = task.local_meta
    metrics = {}
    started = time.monotonic_ns()
    try:
        try:
            response = solution(task)
            if inspect.isawaitable(response):
                try:
                    asyncio.get_running_loop()
                except RuntimeError:
                    response = asyncio.run(_await_solution(response))
                else:
                    # A synchronous entry called inside an event loop cannot nest asyncio.run.
                    with ThreadPoolExecutor(max_workers=1) as worker:
                        response = worker.submit(asyncio.run, _await_solution(response)).result()
        finally:
            # Only the solution call: excludes queueing, result serialization and BLS writes.
            latency = (time.monotonic_ns() - started) / 1_000_000_000
        if not isinstance(response, Response):
            response = Response(response)
        result.update(state="SUCCESS", experimentOutput=_result_text(response.output))
        metrics = response.metrics()
    except (Exception, asyncio.CancelledError) as exc:
        # Python 3.9 can wrap a cancellation in an empty CancelledError.
        if (isinstance(exc, asyncio.CancelledError) and not exc.args
                and isinstance(exc.__context__, asyncio.CancelledError)):
            exc = exc.__context__
        response = exc
        error_type = type(exc).__name__
        if "command" in meta and isinstance(exc, subprocess.TimeoutExpired):
            message = f"Command timed out after {exc.timeout} seconds"
        else:
            message = str(exc) or repr(exc) or error_type
        result.update(state="FAILED", experimentOutput=f"ERROR: {error_type} - {message}")
    result["traceId"] = getattr(response, "trace_id", None) or ""
    result["sessionId"] = getattr(response, "session_id", None) or ""
    if result["sessionId"]:
        meta["session_id"] = result["sessionId"]
    metrics["latency"] = latency
    result["experimentMetrics"] = metrics
    result["experimentInput"] = task.experiment_input if task.experiment_input is not None else "null"
    result["endTimestamp"] = time.time_ns() // 1000000
    return {"result": result, "meta": meta}


def _load_records(apm, snapshot):
    dataset = snapshot.get("dataset") or {}
    dataset_id = snapshot["experimentStrategy"].get("datasetId") or dataset.get("id")
    if not dataset_id:
        raise ValueError("Run snapshot has no datasetId")
    rows = list(islice(apm.iter_dataset_records(dataset_id), dataset.get("recordCount")))
    if len({row.id for row in rows}) != len(rows):
        raise ValueError("Duplicate dataset record id")
    return dataset_id, rows


def _run(config: ExperimentConfig, solution, *, parallel, n_workers, apm_client, bls_writer):
    if n_workers < 1:
        raise ValueError("n_workers must be positive")
    apm = apm_client if apm_client is not None else APMClient.for_region(config.region, config.credentials)
    # Validate provisioning before creating a run. Do not persist the response tokens.
    instance = apm.describe_apm_instance().get("apmInstance")
    if not isinstance(instance, dict):
        raise SDKError("DescribeApmInstance did not return an available instance")
    if instance.get("state") != "RUNNING":
        raise SDKError("APM instance must be RUNNING before an experiment can start")
    apm_instance_id = instance.get("id")
    if not isinstance(apm_instance_id, str) or not apm_instance_id.strip():
        raise SDKError("DescribeApmInstance returned no valid instance id")
    # Route results by instance; no instance ID is repeated in the log body.
    writer = bls_writer or BLSWriter(config.bls_endpoint, config.bls_project,
                                    f"{apm_instance_id}-experiment-results", config.credentials)
    root = Path(config.result_dir).resolve()
    root.mkdir(parents=True, exist_ok=True)
    run_id = apm.create_experiment_run(config.experiment_strategy_id, config.experiment_name)
    # Never use an untrusted remote id as a filesystem path.
    directory = root / uuid.uuid5(uuid.NAMESPACE_URL, run_id).hex
    # Claim this run atomically; another local runner may have validated the same snapshot.
    summary = RunSummary(run_id=run_id, state="PENDING", total=0, succeeded=0, failed=0,
                         acknowledged=0, result_dir=str(directory))

    def persist():
        try:
            save_json(directory / "run.json", asdict(summary))
        except OSError as exc:
            logging.getLogger(__name__).warning("Run %s summary write failed: %s", run_id, exc)

    def report_final(reason=None):
        try:
            apm.update_experiment_run(run_id, summary.state, reason=reason, statistics=summary.statistics)
            summary.cloud_final_state_reported = True
        except Exception as exc:
            summary.state_report_error = f"{type(exc).__name__}: {exc}"
        persist()

    try:
        directory.mkdir()
    except FileExistsError:
        # A second caller must never overwrite a locally claimed run.
        raise
    except OSError as exc:
        try:
            apm.update_experiment_run(run_id, "FAILED", reason=f"{type(exc).__name__}: {exc}",
                                      statistics=summary.statistics)
        finally:
            raise exc
    try:
        persist()
        snapshot = apm.describe_experiment_run(run_id)
    except BaseException as exc:
        summary.state = "FAILED"
        report_final(f"{type(exc).__name__}: {exc}")
        raise
    strategy = snapshot.get("experimentStrategy") or {}
    if (snapshot.get("id") != run_id or strategy.get("id") != config.experiment_strategy_id
            or snapshot.get("executeType") != "LOCAL"):
        raise ValueError("Expected a LOCAL run for the requested experiment strategy")
    if snapshot.get("state") != "PENDING":
        raise ValueError("Only PENDING runs can be started")
    try:
        evaluation = strategy.get("evaluation") or {}
        completion_state = "EVALUATING" if evaluation.get("evaluators") else "COMPLETED"
        dataset_id, rows = _load_records(apm, snapshot)
        summary.total = len(rows)
        # Round each threshold up to a whole row. The final state carries the 100% report.
        progress_rows = {(summary.total * percent + 99) // 100 for percent in (25, 50)}
        progress_rows.discard(summary.total)
        save_json(directory / "snapshot.json", snapshot)
        apm.update_experiment_run(run_id, "RUNNING")
        summary.state = "RUNNING"
        persist()

        def consume(record):
            result = record["result"]
            result_id = result["experimentResultId"]
            save_json(directory / (result_id + ".json"), record)
            if result["state"] == "SUCCESS":
                summary.succeeded += 1
                counter = "successResultCount"
            else:
                summary.failed += 1
                counter = "failedResultCount"
            try:
                writer.write(result)
            except Exception as exc:
                logging.getLogger(__name__).warning(
                    "BLS upload failed for run %s, result %s (%s). Result saved locally.", run_id, result_id, exc
                )
                return
            summary.acknowledged += 1
            summary.statistics[counter] += 1
            usage = result["experimentMetrics"]
            summary.statistics["inputTokenCount"] += usage.get("inputTokens", 0)
            summary.statistics["outputTokenCount"] += usage.get("outputTokens", 0)
            if summary.acknowledged in progress_rows:
                persist()
                try:
                    apm.update_experiment_run(run_id, statistics=summary.statistics.copy())
                except Exception as exc:
                    logging.getLogger(__name__).warning("Run %s progress update failed at %d/%d: %s",
                                                        run_id, summary.acknowledged, summary.total, exc)

        if parallel:
            with ThreadPoolExecutor(max_workers=n_workers) as pool:
                pending = set()
                for row in rows:
                    pending.add(pool.submit(_execute, row, solution, run_id, config, dataset_id))
                    if len(pending) == n_workers:
                        done, pending = wait(pending, return_when=FIRST_COMPLETED)
                        for future in done:
                            consume(future.result())
                for future in as_completed(pending):
                    consume(future.result())
        else:
            for row in rows:
                consume(_execute(row, solution, run_id, config, dataset_id))
        summary.state = completion_state
    except BaseException as exc:
        summary.state = "FAILED"
        report_final(f"{type(exc).__name__}: {exc}")
        raise
    # A failed completion report must not send a contradictory FAILED report:
    # the server may already have accepted the state update.
    report_final()
    if not summary.cloud_final_state_reported:
        raise RunError(summary)
    return summary


def run_experiment(config, solution, *, apm_client=None, bls_writer=None):
    """Execute the run's dataset one row at a time on the calling thread."""
    return _run(config, solution, parallel=False, n_workers=1, apm_client=apm_client, bls_writer=bls_writer)


def run_experiment_parallel(config, solution, *, n_workers=4, apm_client=None, bls_writer=None):
    """Process up to n_workers dataset rows concurrently and return the run summary."""
    return _run(config, solution, parallel=True, n_workers=n_workers, apm_client=apm_client, bls_writer=bls_writer)
