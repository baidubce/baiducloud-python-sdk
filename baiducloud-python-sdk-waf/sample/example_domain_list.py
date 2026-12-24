"""
Example for waf domain_list method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_waf.api.waf_client import WafClient
from baiducloud_python_sdk_waf import models as waf_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = WafClient(bce_client_config)
        request = waf_models.DomainListRequest(
            page_no=0,
            page_size=0,
            waf_type="",
            instance_name="",
            instance_id="",
            subdomain="",
            defense_switch=0,
            hc_status=0,
        )
        res = client.domain_list(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
