import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_apm.experiment import (
    DatasetRecord, ExperimentConfig, Task, default_response_parser, http_solution_with,
    run_experiment, run_experiment_parallel, runner,
)


class ExperimentTest(unittest.TestCase):
    def test_token_names_are_normalized_during_parsing(self):
        body = {"usage": {"input_tokens": 2, "prompt_tokens": 8, "output_tokens": -1,
                          "completion_tokens": 3, "total_tokens": 6}}
        response = default_response_parser(body, {})
        expected = {"inputTokens": 2, "outputTokens": 3, "totalTokens": 6}
        self.assertEqual(response.usage, expected)
        self.assertEqual(response.metrics(), expected)
        self.assertEqual(response.output["usage"]["input_tokens"], 2)

    def test_stream_merges_token_aliases_before_deriving_total(self):
        stream = io.BytesIO(b'data: {"usage":{"prompt_tokens":2,"completion_tokens":1}}\n\n'
                            b'data: {"usage":{"output_tokens":4}}\n\n')
        stream.headers = {"Content-Type": "text/event-stream"}
        with patch("urllib.request.OpenerDirector.open", return_value=stream):
            response = http_solution_with("https://agent.example")(Task("row", {}))
        self.assertEqual(response.usage, {"inputTokens": 2, "outputTokens": 4})
        self.assertEqual(response.metrics()["totalTokens"], 6)

    def _apm(self, count):
        apm = Mock()
        apm.describe_apm_instance.return_value = {"apmInstance": {"id": "apm", "state": "RUNNING"}}
        apm.create_experiment_run.return_value = "run"
        apm.describe_experiment_run.return_value = {
            "id": "run", "executeType": "LOCAL", "state": "PENDING",
            "experimentStrategy": {"id": "strategy", "datasetId": "dataset"},
        }
        apm.iter_dataset_records.return_value = [DatasetRecord(str(i), {"input": "question"}) for i in range(count)]
        return apm

    def test_dataset_record_creation_time_in_results(self):
        """Keep the source timestamp on successful and failed calls, including milliseconds."""
        apm, writer = self._apm(3), Mock()
        rows = apm.iter_dataset_records.return_value
        rows[0].timestamp = "2026-09-10T03:33:17Z"
        rows[1].timestamp = "2026-09-10T03:33:17.713Z"
        solution = Mock(side_effect=["answer", RuntimeError("agent failed"), "answer"])
        with TemporaryDirectory() as folder:
            config = ExperimentConfig("strategy", "bj", BceCredentials("ak", "sk"), result_dir=folder)
            run_experiment(config, solution, apm_client=apm, bls_writer=writer)
        timestamps = [call.args[0]["datasetRecordCreatedTimestamp"] for call in writer.write.call_args_list]
        self.assertEqual(timestamps, [1789011197000, 1789011197713, 0])

    def test_bls_failure_warns_and_continues(self):
        for run in (run_experiment, run_experiment_parallel):
            with self.subTest(run=run.__name__), TemporaryDirectory() as folder:
                apm, writer = self._apm(8), Mock()
                writer.write.side_effect = [OSError("BLS unavailable")] + [None] * 7
                config = ExperimentConfig("strategy", "bj", BceCredentials("ak", "sk"), result_dir=folder)
                with self.assertLogs(runner.__name__, level="WARNING") as logs:
                    summary = run(config, lambda task: "answer", apm_client=apm, bls_writer=writer)
                result_id = writer.write.call_args_list[0].args[0]["experimentResultId"]
                self.assertIn(result_id, logs.output[0])
                self.assertTrue((Path(summary.result_dir) / (result_id + ".json")).is_file())
                self.assertEqual(writer.write.call_count, 8)
                self.assertEqual((summary.succeeded, summary.failed, summary.acknowledged), (8, 0, 7))
                final = apm.update_experiment_run.call_args
                self.assertEqual(final.args, ("run", "COMPLETED"))
                self.assertEqual(final.kwargs["statistics"]["successResultCount"], 7)

    def test_final_report_survives_summary_write_failure(self):
        apm, writer = self._apm(1), Mock()

        def save(path, value):
            if path.name == "run.json" and value["state"] == "COMPLETED":
                self.assertTrue(value["cloud_final_state_reported"])
                raise OSError("disk full")

        with TemporaryDirectory() as folder, patch.object(runner, "save_json", save):
            config = ExperimentConfig("strategy", "bj", BceCredentials("ak", "sk"), result_dir=folder)
            with self.assertLogs(runner.__name__, level="WARNING"):
                summary = run_experiment(config, lambda task: "answer", apm_client=apm, bls_writer=writer)
        self.assertEqual([c.args for c in apm.update_experiment_run.call_args_list],
                         [("run", "RUNNING"), ("run", "COMPLETED")])
        self.assertEqual(summary.acknowledged, 1)
        self.assertTrue(summary.cloud_final_state_reported)

    def test_parser_error_preserves_ids_without_retry(self):
        for content_type, data in (("application/json", b'{"traceId":"other"}'),
                                   ("text/event-stream", b'data: {"sessionId":"session"}\n\n')):
            with self.subTest(content_type=content_type):
                response = io.BytesIO(data)
                response.headers = {"Content-Type": content_type, "TraceId": "trace"}
                if content_type == "application/json":
                    response.headers["X-Session-Id"] = "session"
                solution = http_solution_with("https://agent.example", method="GET",
                                              response_parser=Mock(side_effect=OSError("parser failed")))
                with patch("urllib.request.OpenerDirector.open", return_value=response) as send:
                    with self.assertRaisesRegex(OSError, "parser failed") as failure:
                        solution(Task("row", {}))
                send.assert_called_once()
                self.assertEqual(failure.exception.trace_id, "trace")
                self.assertEqual(failure.exception.session_id, "session")
