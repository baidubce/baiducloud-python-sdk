"""
Example for mongodb create_custom_parameter_template method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_mongodb.api.mongodb_client import MongodbClient
from baiducloud_python_sdk_mongodb import models as mongodb_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = MongodbClient(bce_client_config)
        parameters = mongodb_models.Array(
            name="",
            value="",
            uuid="",
            instance_name="",
            instance_id="",
            instance_uuid="",
            region="",
            zone="",
            status="",
            create_time="",
            apply_time="",
            deleted=False,
            default_value="",
            candidates="",
            need_restart=False,
            modifiable=False,
            description_chinese="",
            description_english="",
        )
        request = mongodb_models.CreateCustomParameterTemplateRequest(
            name="",
            cluster_type="",
            engine_version="",
            parameters_name="",
            parameters_value="",
            description="",
            source_template_id="",
            parameters=parameters,
        )
        res = client.create_custom_parameter_template(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
