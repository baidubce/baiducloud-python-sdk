"""
Example for kms generate_data_key method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_kms.api.kms_client import KmsClient
from baiducloud_python_sdk_kms import models as kms_models

if __name__ == '__main__':
    try:
        endpoint = KmsClient.DEFAULT_ENDPOINT

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = KmsClient(bce_client_config)
        request = kms_models.GenerateDataKeyRequest(key_id="Your Key ID", number_of_bytes=32)
        res = client.generate_data_key(request)
        print("Data key received", bool(res.plaintext and res.ciphertext))
    except exception.BceHttpClientError as e:
        print("KMS request failed", e.status_code, e.code, e.request_id)
