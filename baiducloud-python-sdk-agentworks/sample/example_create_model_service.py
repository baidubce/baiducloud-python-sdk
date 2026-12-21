"""
Example for agentworks create_model_service method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.auth.api_key_credentials import ApiKeyCredentials
from baiducloud_python_sdk_core.auth.access_token_credentials import AccessTokenCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_agentworks.api.agentworks_client import AgentworksClient
from baiducloud_python_sdk_agentworks import models as agentworks_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        # access_key_id = "Your Ak"
        # secret_access_key = "Your Sk"
        # bce_client_config = BceClientConfiguration(credentials=BceCredentials(access_key_id, secret_access_key),
        # endpoint=endpoint)

        # ==== AccessToken 鉴权（API Key / Secret Key 换取 AccessToken）====
        # api_key = "Your ApiKey"
        # secret_key = "Your SecretKey"
        # bce_client_config = BceClientConfiguration(credentials=AccessTokenCredentials(api_key, secret_key),
        # endpoint=endpoint)

        # ==== API Key 鉴权 ====
        api_key = "Your ApiKey"
        bce_client_config = BceClientConfiguration(credentials=ApiKeyCredentials(api_key), endpoint=endpoint)

        client = AgentworksClient(bce_client_config)
        request = agentworks_models.CreateModelServiceRequest(
            source="", model_name="", base_url="", api_key="", context_window=0, max_output=0, downstream_model_id=""
        )
        res = client.create_model_service(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
