"""
Example for bls parse_sample_log_v3 method.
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
        process_config = bls_models.ProcessConfig(
            sample_log="",
            regex="",
            separator="",
            quote="",
            kv_key_index=0,
            kv_value_index=0,
            renames=[],
            collect=[],
            drop=[],
            bls_field="",
            mode="",
            match="",
            replacement="",
            result="",
            key="",
            iv="",
            pad_style="",
            input_format="",
            output_format="",
            custom_separator="",
            keys="",
            data_type="",
            discard_on_failure=False,
            keep_original=False,
        )
        request = bls_models.ParseSampleLogV3Request(parse="", process_type="", process_config=process_config)
        res = client.parse_sample_log_v3(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
