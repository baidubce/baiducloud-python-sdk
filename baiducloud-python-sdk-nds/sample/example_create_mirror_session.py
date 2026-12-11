"""
Example for nds create_mirror_session method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_nds.api.nds_client import NdsClient
from baiducloud_python_sdk_nds import models as nds_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = NdsClient(bce_client_config)
        request = nds_models.CreateMirrorSessionRequest(
            name="",
            source_type="",
            source_id="",
            dest_type="",
            dest_id="",
            traffic_mirror_rule_group_id="",
            client_token="",
            description="",
            source_root_id="",
            vni=0,
            packet_length=0,
        )
        res = client.create_mirror_session(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
