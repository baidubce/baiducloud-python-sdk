"""Shared dataset, task, response and execution-summary models."""
import sys
from dataclasses import dataclass, field
from typing import Optional

from .transport import json_text


DATASET_FIELDS = ("input", "expectedOutput", "metadata")


def _result_text(value):
    return value if isinstance(value, str) else json_text(value)


@dataclass
class DatasetRecord:
    """Cloud row identity is separate from input, expectedOutput and metadata."""
    id: str
    data: dict
    timestamp: str = ""


@dataclass
class Task:
    """A dataset row passed to the solution, with column values available in task.input."""

    id: str
    input: dict
    experiment_input: Optional[str] = None
    local_meta: dict = field(default_factory=dict, init=False, repr=False)

    def record_input(self, value):
        """Capture the rendered business input before executing, without HTTP headers."""
        self.experiment_input = _result_text(value)


@dataclass
class Response:
    """The output, trace and session IDs, and usage metrics for one task."""

    output: object
    reply: object = None
    session_id: Optional[str] = None
    trace_id: Optional[str] = None
    usage: dict = field(default_factory=dict)
    ttft: Optional[float] = None

    def __post_init__(self):
        # Resolve model aliases once, before streaming events are merged.
        usage = self.usage
        self.usage = {}
        if not isinstance(usage, dict) or not usage:
            return
        for target, aliases in (
            ("inputTokens", ("input_tokens", "prompt_tokens")),
            ("outputTokens", ("output_tokens", "completion_tokens")),
            ("totalTokens", ("total_tokens",)),
        ):
            for name in (*aliases, target):
                value = usage.get(name)
                if (isinstance(value, (int, float)) and not isinstance(value, bool)
                        and 0 <= value < 2**63 and int(value) == value):
                    self.usage[target] = int(value)
                    break

    def metrics(self):
        """Derive a missing total only after all usage events have been merged."""
        metrics = self.usage.copy()
        if "totalTokens" not in metrics and "inputTokens" in metrics and "outputTokens" in metrics:
            total = metrics["inputTokens"] + metrics["outputTokens"]
            if total < 2**63:
                metrics["totalTokens"] = total
        value = self.ttft
        if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value <= sys.float_info.max:
            metrics["ttft"] = float(value)
        return metrics


@dataclass
class RunSummary:
    """Local execution counts, confirmed uploads, and the status of the final report to APM."""

    run_id: str
    state: str  # Local execution state, never a claim about cloud state.
    total: int
    succeeded: int
    failed: int
    acknowledged: int
    result_dir: str
    cloud_final_state_reported: bool = False  # Terminal execution report acknowledged, not evaluation completion.
    state_report_error: str = ""
    # Only count records confirmed by BLS in the statistics reported to APM.
    statistics: dict[str, int] = field(default_factory=lambda: {
        "successResultCount": 0, "failedResultCount": 0, "inputTokenCount": 0, "outputTokenCount": 0,
    })
