"""
Example for kms import_asymmetric_key method.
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
        request = kms_models.ImportAsymmetricKeyRequest(
            key_id="",
            import_token="",
            encrypted_key_encryption_key="",
            encrypted_rsa_key_public_key_der="",
            encrypted_rsa_key_encrypted_d="",
            encrypted_rsa_key_encrypted_p="",
            encrypted_rsa_key_encrypted_q="",
            encrypted_rsa_key_encrypted_dp="",
            encrypted_rsa_key_encrypted_dq="",
            encrypted_rsa_key_encrypted_qinv="",
            encrypted_sm2_key=None,
            encrypted_sm2_key_public_key_der="",
            encrypted_sm2_key_encrypted_private_key="",
            asymmetric_key_spec="",
            asymmetric_key_usage="",
            encrypted_rsa_key=None,
        )
        res = client.import_asymmetric_key(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
