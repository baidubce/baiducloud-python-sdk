"""
Example for apm describe_evaluation_result_groups method.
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
        request = apm_models.DescribeEvaluationResultGroupsRequest(
            evaluation_run_id="",
            begin_timestamp=0,
            end_timestamp=0,
            service="",
            evaluator_name="",
            session_id="",
            trace_id="",
            dataset_record_id="",
            data_input="",
            score_values=[],
            state="",
            min_normalized_score=0.0,
            max_normalized_score=0.0,
            min_normalized_score_avg=0.0,
            max_normalized_score_avg=0.0,
            page_no=0,
            page_size=0,
        )
        res = client.describe_evaluation_result_groups(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
