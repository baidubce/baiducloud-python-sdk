"""
Example for cfc create_event_source_mapping method.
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
        request = cfc_models.CreateEventSourceMappingRequest(
            function_name="",
            batch_size=0,
            event_source_brn="",
            starting_position="",
            enabled=False,
            type="",
            starting_position_timestamp="",
            cluster_id="",
            consumer_group_id="",
            user_name="",
            password="",
            meta_host_endpoint="",
            meta_host_port=0,
            cluster_name="",
            pipe_name="",
            pipelet_num=0,
            start_point=0,
            acl_name="",
            acl_password="",
        )
        res = client.create_event_source_mapping(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
