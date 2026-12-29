"""Shared configuration for the APM and BLS SDK clients."""
import json
from urllib.parse import urlsplit

from baiducloud_python_sdk_core import protocol
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_core.exception import BceHttpClientError
from baiducloud_python_sdk_core.retry.retry_policy import NoRetryPolicy


def json_text(value):
    """Serialize a value as compact JSON while preserving Unicode characters."""
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


class SDKError(RuntimeError):
    """Base exception for experiment SDK request and reporting failures."""


def client_config(credentials: BceCredentials, endpoint: str, timeout: float) -> BceClientConfiguration:
    """Build a Core SDK configuration with a timeout in seconds and retries disabled."""
    if timeout <= 0:
        raise ValueError("timeout must be positive")
    parts = urlsplit(endpoint)
    if (parts.scheme not in ("http", "https") or not parts.hostname or parts.username is not None
            or parts.path not in ("", "/") or parts.query or parts.fragment):
        raise ValueError("endpoint must be an HTTP(S) origin without credentials")
    return BceClientConfiguration(
        credentials=credentials,
        endpoint=endpoint,
        protocol=protocol.HTTPS if parts.scheme == "https" else protocol.HTTP,
        connection_timeout_in_mills=int(timeout * 1000),
        # Creating a run and appending BLS records are not idempotent.
        retry_policy=NoRetryPolicy(),
    )


def sdk_request(method, *args, **kwargs):
    """Keep SDK tracebacks and signed request details out of local experiment reports."""
    try:
        return method(*args, **kwargs)
    except BceHttpClientError as exc:
        if exc.status_code:
            raise SDKError(f"HTTP {exc.status_code}, request_id={exc.request_id or ''}") from None
        if isinstance(exc.last_error, json.JSONDecodeError):
            raise SDKError("The service returned an invalid JSON response") from None
        raise SDKError(f"HTTP transport failed ({type(exc.last_error).__name__})") from None
