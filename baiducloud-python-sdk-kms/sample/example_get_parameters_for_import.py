"""
Example for kms get_parameters_for_import method.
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
        request = kms_models.GetParametersForImportRequest(
            key_id="Your Key ID",
            wrapping_algorithm="RSAES_PKCS1_V1_5",
            wrapping_key_spec="RSA_2048",
            public_key_encoding="BASE64",
        )
        res = client.get_parameters_for_import(request)
        print("Import parameters valid until", res.token_valid_till)
    except exception.BceHttpClientError as e:
        print("KMS request failed", e.status_code, e.code, e.request_id)
