"""
Example for apm describe_annotation_queue_items method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_apm.api.apm_client import ApmClient
from baiducloud_python_sdk_apm import models as apm_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = ApmClient(bce_client_config)
        request = apm_models.DescribeAnnotationQueueItemsRequest(
            queue_id="",
            page_no=0,
            page_size=0,
            status="",
            trace_ids=[],
            annotator="",
            input_output_keyword="",
            min_normalized_score_avg=0.0,
            max_normalized_score_avg=0.0,
            score_filters=[],
            order_by="",
            order="",
        )
        res = client.describe_annotation_queue_items(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
