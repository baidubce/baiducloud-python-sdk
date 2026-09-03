"""
Example for cfc update_function_config method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_cfc.api.cfc_client import CfcClient
from baiducloud_python_sdk_cfc import models as cfc_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = CfcClient(bce_client_config)
        environment = cfc_models.Environment(variables=None)
        vpc_config = cfc_models.VpcConfig(vpc_id="", subnet_ids=[], security_group_ids=[])
        request = cfc_models.UpdateFunctionConfigRequest(
            function_name="",
            timeout=0,
            description="",
            handler="",
            runtime="",
            environment=environment,
            memory_size=0,
            log_type="",
            log_bos_dir="",
            vpc_config=vpc_config,
            dead_letter_topic="",
        )
        res = client.update_function_config(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
