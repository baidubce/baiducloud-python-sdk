"""
Example for mongodb create_a_replica_set_instance method.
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
        subnets = mongodb_models.SubnetModel(zone_name="", subnet_id="")
        tags = mongodb_models.TagModel(tag_key="", tag_value="")
        request = mongodb_models.CreateAReplicaSetInstanceRequest(
            billing=billing,
            storage_engine="",
            engine_version="",
            db_instance_cpu_count=0,
            db_instance_memory_capacity=0,
            db_instance_storage=0,
            voting_member_num=0,
            readonly_node_num=0,
            client_token="",
            purchase_count=0,
            db_instance_name="",
            db_instance_type="",
            account_password="",
            db_instance_storage_type="",
            src_db_instance_id="",
            backup_id="",
            vpc_id="",
            subnets=subnets,
            restore_time="",
            res_group_id="",
            tags=tags,
        )
        res = client.create_a_replica_set_instance(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
