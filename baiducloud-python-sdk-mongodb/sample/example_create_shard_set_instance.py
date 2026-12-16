"""
Example for mongodb create_shard_set_instance method.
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
        billing = mongodb_models.Billing(payment_timing="", reservation=None)
        request = mongodb_models.CreateShardSetInstanceRequest(
            billing=billing,
            storage_engine="",
            engine_version="",
            client_token="",
            purchase_count=0,
            db_instance_name="",
            db_instance_type="",
            mongos_count=0,
            mongos_cpu_count=0,
            mongos_memory_capacity=0,
            shard_count=0,
            shard_cpu_count=0,
            shard_memory_capacity=0,
            shard_storage=0,
            shard_storage_type="",
            account_password="",
            src_db_instance_id="",
            backup_id="",
            vpc_id="",
            subnets=[],
            restore_time="",
            res_group_id="",
            tags=[],
        )
        res = client.create_shard_set_instance(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
