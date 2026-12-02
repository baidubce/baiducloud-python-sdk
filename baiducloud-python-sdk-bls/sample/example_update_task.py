"""
Example for bls update_task method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_bls.api.bls_client import BlsClient
from baiducloud_python_sdk_bls import models as bls_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = BlsClient(bce_client_config)

        process_config = bls_models.ProcessConfig(
            sample_log="",
            regex="",
            separator="",
            quote="",
            kv_key_index=0,
            kv_value_index=0,
            renames=[],
            collect=[],
            drop=[],
            bls_field="",
            mode="",
            match="",
            replacement="",
            result="",
            key="",
            iv="",
            pad_style="",
            input_format="",
            output_format="",
            custom_separator="",
            keys="",
            data_type="",
            discard_on_failure=False,
            keep_original=False,
        )
        src_config = bls_models.SrcConfig(
            src_type="",
            log_type="",
            src_dir="",
            matched_pattern="",
            ignore_pattern="",
            time_format="",
            ttl=0,
            use_multiline=False,
            multiline_regex="",
            recursive_dir=False,
            process_type="",
            process_config=process_config,
            log_time="",
            timestamp_key="",
            date_format="",
            filter_expr="",
            addition_config=None,
            meta_env=[],
            meta_label=[],
            meta_container=[],
            meta_to_fields=False,
            harvester_limit=0,
        )

        dest_config = bls_models.DestConfig(
            bos_path="",
            partition_format_ts="",
            partition_format_log_stream=False,
            max_object_size=0,
            compress_type="",
            deliver_interval=0,
            storage_format="",
            csv_headline=False,
            csv_delimiter="",
            csv_quote="",
            null_identifier="",
            selected_column_name="",
            selected_column_type="",
            fields_name=[],
            fields_type=[],
            shipper_type="",
            kafka_config="",
            dest_type="",
            log_store="",
            rate_limit=0,
            client_count=0,
        )
        config = bls_models.TaskConfig(src_config=src_config, dest_config=dest_config)
        request = bls_models.UpdateTaskRequest(task_id="", name="", config=config, hosts=[], tags=[])
        res = client.update_task(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
