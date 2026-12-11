"""
Example for nds create_rule method.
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
        request = nds_models.CreateRuleRequest(
            traffic_mirror_rule_group_id="",
            strategy="",
            direction="",
            ip_version=0,
            priority=0,
            protocol="",
            src_ip="",
            src_port_range="",
            dest_ip="",
            dest_port_range="",
            client_token="",
            description="",
        )
        res = client.create_rule(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
