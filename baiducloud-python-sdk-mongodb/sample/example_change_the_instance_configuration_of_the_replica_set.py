"""
Example for mongodb change_the_instance_configuration_of_the_replica_set method.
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
        request = mongodb_models.ChangeTheInstanceConfigurationOfTheReplicaSetRequest(
            db_instance_id="",
            db_instance_cpu_count=0,
            db_instance_memory_capacity=0,
            db_instance_storage=0,
            client_token="",
            voting_member_num=0,
        )
        res = client.change_the_instance_configuration_of_the_replica_set(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
