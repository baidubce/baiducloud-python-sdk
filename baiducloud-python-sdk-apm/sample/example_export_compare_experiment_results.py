"""
Example for apm export_compare_experiment_results method.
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
        request = apm_models.ExportCompareExperimentResultsRequest(
            base_experiment_run_id="",
            compare_expriment_run_ids=[],
            export_format="",
            dataset_record_id="",
            state="",
            evaluation_state="",
            evaluation_results=[],
            evaluation_results_delta=[],
            dataset_records=[],
            export_contents=[],
        )
        res = client.export_compare_experiment_results(request)
        content = res.object_content.read().decode('utf-8')
        print(content)
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
