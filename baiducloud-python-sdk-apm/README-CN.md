[English](README.md) | 简体中文

## Baidu Cloud apmApi SDK for Python

## 要求

- Python >=2.7, !=3.0.*, !=3.1.*, !=3.2.*, <4

## 安装

- **使用 pip 安装(推荐)**

如未安装 `pip`, 请先至pip官网 [pip user guide](https://pip.pypa.io/en/stable/installing/ "pip User Guide") 安装pip .

```bash
# 安装 baiducloud_python_sdk_apm
pip install baiducloud_python_sdk_apm
```

## 问题

[提交 Issue](https://github.com/baidubce/baiducloud-python-sdk/issues/new)，不符合指南的问题可能会立即关闭。

## 使用说明

[快速使用](https://github.com/baidubce/baiducloud-python-sdk/blob/master/docs/Usage-CN.md)

### 单轮本地实验（Python 3.9 及以上）

设置环境变量 `BCE_ACCESS_KEY_ID` 和 `BCE_SECRET_ACCESS_KEY`，将示例中的实验策略 ID、实例地域和 Agent 地址替换为实际值。只需填写一次实例地域，北京填 `region="bj"`，苏州填 `region="su"`。SDK 从该地域的 APM 读取策略关联的数据集，将结果写入同地域的 BLS，自动确定服务地址和结果日志集。可在 `ExperimentConfig` 中指定 `experiment_name`，省略或留空时默认为 `experimentA`。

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

SDK 为每条样本创建一个 `task`，调用 `build_body(task)` 生成 JSON 请求体。按 Agent 的接口格式调整返回值即可。例如，样本输入是包含 `question` 字段的对象时，用 `task.input["input"]["question"]` 读取问题。

也可以用 `command_solution_with` 执行本地命令，或将接收 `task` 的 Python 函数直接传给 `run_experiment_parallel`。

## 发行说明

每个版本的详细更改记录在[发行说明](./ChangeLog.md)中。

## 相关

- [最新源码](https://github.com/baidubce/baiducloud-python-sdk)

## 许可证

[Apache-2.0](http://www.apache.org/licenses/LICENSE-2.0)