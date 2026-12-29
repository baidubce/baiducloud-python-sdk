"""Adapt the APM and BLS SDK models to the local experiment runner."""
import time

from baiducloud_python_sdk_apm import models as apm
from baiducloud_python_sdk_apm.api.apm_client import ApmClient
from baiducloud_python_sdk_bls.api.bls_client import BlsClient
from baiducloud_python_sdk_bls.models import LogRecord, PushLogRecordRequest
from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_core.http import http_methods

from .config import DEFAULT_EXPERIMENT_NAME, regional_endpoint
from .models import DATASET_FIELDS, DatasetRecord
from .transport import SDKError, client_config, json_text, sdk_request


class _InstanceResponse(BceResponse):
    # DescribeApmInstance has no generated response model yet.
    def from_dict(self, data):
        """Keep all fields from the untyped DescribeApmInstance response."""
        self._map = data
        return self


def _result(method, *args, **kwargs):
    data = sdk_request(method, *args, **kwargs).to_dict() or {}
    if data.get("success") is not True or data.get("code") != "OK":
        raise SDKError(f"{method.__name__} did not acknowledge success")
    # SDK response metadata contains HTTP headers. Keep it out of snapshots.
    data.pop("metadata", None)
    return data


class APMClient:
    """APM client for managing local experiment runs and reading their datasets."""

    @classmethod
    def for_region(cls, region, credentials, *, timeout=10.0):
        """Create a client for the APM endpoint in the specified region."""
        return cls(regional_endpoint("apm", region), credentials, timeout=timeout)

    def __init__(self, endpoint, credentials, *, timeout=10.0):
        self.client = ApmClient(client_config(credentials, endpoint, timeout))

    def describe_apm_instance(self):
        """Fetch the APM instance used to locate the experiment result log store."""
        return _result(self.client._send_request, http_methods.POST, b"/v1/apm", body=b"{}",
                       params={"action": "DescribeApmInstance"}, model=_InstanceResponse)

    def create_experiment_run(self, experiment_strategy_id, name=DEFAULT_EXPERIMENT_NAME):
        """Create a local run for the selected strategy and return its ID."""
        request = apm.CreateExperimentRunRequest(experiment_strategy_id, name, "LOCAL")
        result = _result(self.client.create_experiment_run, request)
        if not result.get("id"):
            raise SDKError("CreateExperimentRun returned no id")
        return result["id"]

    def describe_experiment_run(self, run_id):
        """Fetch the run state and the strategy snapshot captured at creation."""
        return _result(self.client.describe_experiment_run, apm.DescribeExperimentRunRequest(run_id))

    def describe_dataset_records(self, dataset_id, *, query="match *", marker=""):
        """Fetch up to 100 matching dataset rows starting at the supplied marker."""
        request = apm.DescribeDatasetRecordsRequest(dataset_id, query=query, limit=100, marker=marker)
        return _result(self.client.describe_dataset_records, request)

    def iter_dataset_records(self, dataset_id):
        """Yield dataset records across all pages in the order returned by APM."""
        marker = ""
        while True:
            page = self.describe_dataset_records(dataset_id, marker=marker)
            rows = page.get("records")
            if rows is None:
                raise SDKError("DescribeDatasetRecords returned no records field")
            for row in rows:
                if not isinstance(row.get("id"), str) or not row["id"]:
                    raise SDKError("Dataset record requires an id")
                # The generated model omits null values in to_dict(). Restore all task fields.
                fields = {key: row.get(key) for key in DATASET_FIELDS}
                yield DatasetRecord(row["id"], fields, row.get("timestamp", ""))
            marker = page.get("nextMarker")
            if not marker:
                return

    def update_experiment_run(self, run_id, state=None, *, reason=None, statistics=None):
        """Report run state, a failure reason, or execution statistics to APM."""
        stats = None
        if statistics is not None:
            stats = apm.ExperimentRunStatisticsRequest().from_dict(statistics)
        request = apm.UpdateExperimentRunRequest(run_id, state=state, reason=reason, statistics=stats)
        return _result(self.client.update_experiment_run, request)


class BLSWriter:
    """Append individual experiment results to BLS."""

    def __init__(self, endpoint, project, logstore, credentials, *, logstream="offline-experiment", timeout=30.0):
        self.client = BlsClient(client_config(credentials, endpoint, timeout))
        self.project, self.logstore, self.logstream = project, logstore, logstream

    def write(self, result):
        """Append one experiment result to BLS as a JSON log record."""
        record = LogRecord(message=json_text(result), timestamp=int(time.time() * 1000))
        request = PushLogRecordRequest(
            log_store_name=self.logstore,
            log_records=[record],
            project=self.project,
            log_stream_name=self.logstream,
            type="JSON",
        )
        response = sdk_request(self.client.push_log_record, request)
        # A successful BLS append can have an empty HTTP response body.
        if response.success is False or response.code not in (None, "OK", "Success", "success"):
            raise SDKError(f"PushLogRecord rejected, code={response.code}")
