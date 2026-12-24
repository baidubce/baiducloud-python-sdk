"""
Example for aihc create_group_service method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_aihc.api.aihc_client import AihcClient
from baiducloud_python_sdk_aihc import models as aihc_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = AihcClient(bce_client_config)
        ai_gateway = aihc_models.GroupAiGatewayConf(
            aigw_id="", enable_auth=False, strategy="", aigw_name="", version="", protocol=""
        )

        resource_spec = aihc_models.SchedResSpec(cpus=0, memory=0)

        pd_policy = aihc_models.PdSchedPolicy(prefill_policy="", decode_policy="")
        llm_scheduler = aihc_models.LlmSchedulerConf(
            enable=False, replicas=0, resource_spec=resource_spec, policy="", pd_policy=pd_policy, infer_engine=""
        )
        public_model = aihc_models.PublicModelConf(enable=False, model_id="", engine="", scenario="")
        request = aihc_models.CreateGroupServiceRequest(
            group_name="",
            ai_gateway=ai_gateway,
            roles=[],
            client_token="",
            llm_scheduler=llm_scheduler,
            description="",
            public_model=public_model,
        )
        res = client.create_group_service(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
