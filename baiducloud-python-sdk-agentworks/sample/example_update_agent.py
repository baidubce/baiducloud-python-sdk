"""
Example for agentworks update_agent method.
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
        metadata = agentworks_models.Metadata(name="", description="")

        params = agentworks_models.ModelParams(temperature=0.0, top_p=0.0)
        model = agentworks_models.Model(model_id="", params=params)

        limits = agentworks_models.Limits(max_lifetime="", idle_timeout="", max_turns=0)

        cross_vpc = agentworks_models.CrossVPC(vpc_id="", subnet_id="", security_group_id="", route_all_traffic=False)
        network = agentworks_models.Network(
            allow_internet_access=False, allow_out=[], deny_out=[], cross_vpc=cross_vpc
        )

        tools = agentworks_models.ToolsConfig(builtin=[], deny=[], bash=None)
        harness_config = agentworks_models.HarnessConfig(tools=tools)
        spec = agentworks_models.Spec(
            harness_type="",
            harness_version="",
            model=model,
            system_prompt="",
            skills=[],
            setup_script="",
            capabilities=[],
            limits=limits,
            network=network,
            memory_spaces=[],
            mcp_servers=[],
            harness_config=harness_config,
        )
        request = agentworks_models.UpdateAgentRequest(metadata=metadata, spec=spec, agent_id="")
        res = client.update_agent(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
