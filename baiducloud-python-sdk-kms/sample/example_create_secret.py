"""
Example for kms create_secret method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_kms.api.kms_client import KmsClient
from baiducloud_python_sdk_kms import models as kms_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = KmsClient(bce_client_config)
        request = kms_models.CreateSecretRequest(
            secrete_name="",
            secret_type="",
            secret_data="",
            accounts=[],
            accounts_account="",
            accounts_password="",
            user_name="",
            kms_key_id="",
            rds_instance_id="",
            bcc_instance_id="",
            description="",
            rotate_enable=False,
            rotate_interval=0,
            secret_version="",
            password="",
            private_key="",
            public_key="",
        )
        res = client.create_secret(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
