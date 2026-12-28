"""
Example for apm create_evaluation_run method.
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
        run_strategy = apm_models.EvalRunStrategy(
            mode="",
            sample_rate=0.0,
            total_sample_count=0,
            sample_count=0,
            sample_period_seconds=0,
            begin_timestamp="",
            end_timestamp="",
        )
        request = apm_models.CreateEvaluationRunRequest(
            name="", evaluation_strategy_id="", run_strategy=run_strategy, llm_api_id=""
        )
        res = client.create_evaluation_run(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
