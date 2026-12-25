"""
Example for cloudflow create_migration_task method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_cloudflow.api.cloudflow_client import CloudflowClient
from baiducloud_python_sdk_cloudflow import models as cloudflow_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = CloudflowClient(bce_client_config)
        source_config = cloudflow_models.SourceConfig(
            provider="",
            ak="",
            sk="",
            session_token="",
            endpoint="",
            region="",
            bucket="",
            prefixes=[],
            object_begin_time=0,
            object_end_time=0,
            url_list="",
            keep_path=0,
            share_code="",
            share_link="",
            app_id="",
            space_token="",
        )
        destination_config = cloudflow_models.DestinationConfig(
            ak="",
            sk="",
            session_token="",
            bucket="",
            prefix="",
            region="",
            acl="",
            storage_class="",
            endpoint="",
            provider="",
            rename_mode="",
            app_id="",
            space_token="",
        )
        migration_type = cloudflow_models.MigrationType(type="", increase_scan_interval_in_hours=0, increase_times=0)
        daily_schedule = cloudflow_models.DailySchedule(start="", end="")
        validation_method_config = cloudflow_models.ValidationMethodConfig(
            enable_crc64_ecma_validation=False, enable_md5_validation=False
        )
        request = cloudflow_models.CreateMigrationTaskRequest(
            name="",
            strategy="",
            source_config=source_config,
            destination_config=destination_config,
            migration_type=migration_type,
            migration_mode="",
            schedule_start_time=0,
            qps=0,
            performance_setting=[],
            not_include_content=[],
            daily_schedule=daily_schedule,
            validation_method_config=validation_method_config,
            agent_name="",
        )
        res = client.create_migration_task(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
