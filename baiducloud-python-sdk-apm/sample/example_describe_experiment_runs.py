"""
Example for apm describe_experiment_runs method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_apm.api.apm_client import ApmClient
from baiducloud_python_sdk_apm import models as apm_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = ApmClient(bce_client_config)
        request = apm_models.DescribeExperimentRunsRequest(
            begin_timestamp="",
            end_timestamp="",
            page_no=0,
            page_size=0,
            experiment_strategy_id="",
            execute_type="",
            dataset_id="",
            state="",
            name="",
            evaluator_id="",
            target_llm_id="",
            target_agent_id="",
            ids=[],
            order_by="",
            order="",
        )
        res = client.describe_experiment_runs(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
