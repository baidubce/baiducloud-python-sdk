"""
Example for kms put_secret_value method.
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
        request = kms_models.PutSecretValueRequest(
            secret_id="Your Secret ID", secret_version="v2", secret_data="Your New Secret Value"
        )
        res = client.put_secret_value(request)
        print("Secret updated", res.success)
    except exception.BceHttpClientError as e:
        print("KMS request failed", e.status_code, e.code, e.request_id)
