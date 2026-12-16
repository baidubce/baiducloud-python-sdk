"""
Example for mongodb change_backup_strategy method.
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
        request = mongodb_models.ChangeBackupStrategyRequest(
            db_instance_id="",
            auto_backup_enable="",
            preferred_backup_period="",
            preferred_backup_time="",
            backup_method="",
            enable_increment_backup=0,
            backup_retention_period=0,
            incr_backup_retention_period=0,
        )
        res = client.change_backup_strategy(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
