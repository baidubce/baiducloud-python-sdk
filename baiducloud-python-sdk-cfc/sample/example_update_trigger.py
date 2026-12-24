"""
Example for cfc update_trigger method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_cfc.api.cfc_client import CfcClient
from baiducloud_python_sdk_cfc import models as cfc_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = CfcClient(bce_client_config)

        jwks = cfc_models.TriggerJwks(keys=[])
        jwt_config = cfc_models.TriggerJwtConfig(
            jwks=jwks, token_extractors=[], claim_mapping=[], path_match_mode="", path_patterns=[]
        )

        bearer_config = cfc_models.TriggerBearerConfig(tokens=[], path_match_mode="", path_patterns=[])
        data = cfc_models.RelationConfiguration(
            name="",
            group_id="",
            api_name="",
            api_id="",
            group_name="",
            function_brn="",
            method="",
            auth_config="",
            protocol="",
            deploy_stage="",
            stage_tag=[],
            endpoint_prefix="",
            description="",
            var_resource_path="",
            auth_type="",
            is_binary=False,
            internet_forbidden=False,
            jwt_config=jwt_config,
            bearer_config=bearer_config,
            brn="",
            event_type=None,
            resource="",
            status="",
            prefix="",
            suffix="",
            domains=[],
            domain="",
            path="",
            remark="",
            enabled="",
            input="",
            schedule_expression="",
            instance_id="",
            mcp_service_name="",
            access_path="",
            upstream_path="",
            auth_enabled=False,
            allowed_consumers=[],
            mcp_service_type="",
            mcp_protocol="",
            mcp_server_hosts=[],
            create_time="",
            log_stream_name="",
            logrecord="",
            trigger_interval="",
        )
        request = cfc_models.UpdateTriggerRequest(target="", source="", relation_id="", sid="", data=data)
        res = client.update_trigger(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
