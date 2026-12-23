"""
Example for finance query_resource_month_bill method.
"""

from baiducloud_python_sdk_core import exception
from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_finance.api.finance_client import FinanceClient
from baiducloud_python_sdk_finance import models as finance_models

if __name__ == '__main__':
    try:
        endpoint = ""

        # ==== AK/SK 鉴权 ====
        access_key_id = "Your Ak"
        secret_access_key = "Your Sk"
        bce_client_config = BceClientConfiguration(
            credentials=BceCredentials(access_key_id, secret_access_key), endpoint=endpoint
        )

        client = FinanceClient(bce_client_config)
        request = finance_models.QueryResourceMonthBillRequest(
            product_type="",
            month="",
            begin_time="",
            end_time="",
            granularity="",
            service_type="",
            instance_id="",
            query_account_id="",
            show_controversial=False,
            display_system_unit="",
            page_no=0,
            page_size=0,
        )
        res = client.query_resource_month_bill(request)
        print(res.to_json_string())
    except exception.BceHttpClientError as e:
        # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
        print(e.last_error)
        print(e.request_id)
        print(e.code)
