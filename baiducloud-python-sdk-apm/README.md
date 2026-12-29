English | [简体中文](README-CN.md)

## Baidu Cloud apmApi SDK for Python

## Requirements

- Python >=2.7, !=3.0.*, !=3.1.*, !=3.2.*, <4

## Installation

- **Install with pip**

Python SDK uses a common package management tool named `pip`. If pip is not installed, see the [pip user guide](https://pip.pypa.io/en/stable/installing/ "pip User Guide") to install pip.

```bash
# Install the baiducloud_python_sdk_apm
pip install baiducloud_python_sdk_apm
```

## Issues

[Opening an Issue](https://github.com/baidubce/baiducloud-python-sdk/issues/new), Issues not conforming to the guidelines may be closed immediately.

## Usage

[Quick Examples](https://github.com/baidubce/baiducloud-python-sdk/blob/master/docs/Usage-EN.md)

### Single-turn local experiments (Python 3.9 or later)

Set `BCE_ACCESS_KEY_ID` and `BCE_SECRET_ACCESS_KEY` in your environment. Replace the strategy ID, instance region and Agent URL below. Set `region="bj"` for Beijing or `region="su"` for Suzhou. The SDK loads the linked dataset from APM and writes results to BLS in the same region. It selects both endpoints and the result log store. Set `experiment_name` in `ExperimentConfig` to name the run. It defaults to `experimentA` when omitted or blank.

```python
import os

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_apm.experiment import (
    ExperimentConfig,
    http_solution_with,
    run_experiment_parallel,
)

config = ExperimentConfig(
    experiment_strategy_id="your-experiment-strategy-id",
    region="bj",
    credentials=BceCredentials(
        os.environ["BCE_ACCESS_KEY_ID"],
        os.environ["BCE_SECRET_ACCESS_KEY"],
    ),
    experiment_name="experimentA",
)


def build_body(task):
    return {"input": task.input["input"], "stream": False}


solution = http_solution_with("https://agent.example.com/chat", body_builder=build_body)
summary = run_experiment_parallel(config, solution, n_workers=4)
print(summary.run_id, summary.state, summary.succeeded, summary.failed, summary.result_dir)
```

The SDK creates a `task` for each dataset record and calls `build_body(task)` to build the JSON request. Adapt the return value to your Agent's API. For example, if the input is an object with a `question` field, read it with `task.input["input"]["question"]`.

You can also use `command_solution_with` to run a local command, or pass a Python function that accepts a `task` directly to `run_experiment_parallel`.

## Changelog

Detailed changes for each release are documented in the [release notes](./ChangeLog.md).

## References

- [Latest Release](https://github.com/baidubce/baiducloud-python-sdk)

## License

[Apache-2.0](http://www.apache.org/licenses/LICENSE-2.0)