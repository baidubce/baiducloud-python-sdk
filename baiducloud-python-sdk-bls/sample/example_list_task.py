"""
Example for bls list_task method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_bls.api.bls_client import BlsClient
from baiducloud_python_sdk_bls import models as bls_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = BlsClient(bce_client_config)
        request = bls_models.ListTaskRequest(
            task_id_pattern="",
            task_name_pattern="",
            log_store_name_pattern="",
            log_store_name="",
            project="",
            task_status="",
            only_task_status=False,
            order_by="",
            order_dir="",
            offset=0,
            size=0,
            tag_key="",
            tag_value="",
        )
        res = client.list_task(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
