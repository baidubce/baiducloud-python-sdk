"""
Example for finance client.
"""

from .. import _decimal_utils
import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_finance.models.get_renew_resource_list_response import GetRenewResourceListResponse
from baiducloud_python_sdk_finance.models.query_charge_item_bill_response import QueryChargeItemBillResponse
from baiducloud_python_sdk_finance.models.query_cost_share_bill_response import QueryCostShareBillResponse
from baiducloud_python_sdk_finance.models.query_cost_split_bill_response import QueryCostSplitBillResponse
from baiducloud_python_sdk_finance.models.query_monthly_product_bill_response import QueryMonthlyProductBillResponse
from baiducloud_python_sdk_finance.models.query_resource_month_bill_response import QueryResourceMonthBillResponse

_logger = logging.getLogger(__name__)


class FinanceClient(BceBaseClient):
    """
    finance base sdk client
    """

    VERSION_V1 = b'/v1'

    CONSTANT_BILL = b'bill'

    CONSTANT_SHARE = b'share'

    CONSTANT_RESOURCE = b'resource'

    CONSTANT_MONTH = b'month'

    CONSTANT_RENEW = b'renew'

    CONSTANT_LIST = b'list'

    CONSTANT_SUMMARY = b'summary'

    CONSTANT_COST = b'cost'

    CONSTANT_SPLIT = b'split'

    CONSTANT_RULE = b'rule'

    CONSTANT_CREATE = b'create'

    CONSTANT_CHARGEITEM = b'chargeitem'

    def __init__(self, config=None):
        """
        Initialize the finance client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def create_renew_resource_rule(self, request, config=None):
        """
        create_renew_resource_rule

        :param request: Request entity containing all parameters
        :type request: FinanceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            FinanceClient.VERSION_V1,
            FinanceClient.CONSTANT_RENEW,
            FinanceClient.CONSTANT_RESOURCE,
            FinanceClient.CONSTANT_RULE,
            FinanceClient.CONSTANT_CREATE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.POST, path=path, body=request.to_json_string(), config=merged_config)

    def get_renew_resource_list(self, request, config=None):
        """
        get_renew_resource_list

        :param request: Request entity containing all parameters
        :type request: FinanceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetRenewResourceListResponse data
        :rtype: GetRenewResourceListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            FinanceClient.VERSION_V1,
            FinanceClient.CONSTANT_RENEW,
            FinanceClient.CONSTANT_RESOURCE,
            FinanceClient.CONSTANT_LIST,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=GetRenewResourceListResponse,
        )

    def query_charge_item_bill(self, request, config=None):
        """
        query_charge_item_bill

        :param request: Request entity containing all parameters
        :type request: FinanceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryChargeItemBillResponse data
        :rtype: QueryChargeItemBillResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            FinanceClient.VERSION_V1,
            FinanceClient.CONSTANT_BILL,
            FinanceClient.CONSTANT_RESOURCE,
            FinanceClient.CONSTANT_CHARGEITEM,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            body_parser=_decimal_utils.response_parser(
                {
                    "bills": [
                        {
                            "catalogPrice": "decimal",
                            "promotionPrice": "decimal",
                            "originPrice": "decimal",
                            "financePrice": "decimal",
                            "couponPrice": "decimal",
                            "discountCouponPrice": "decimal",
                            "discountPrice": "decimal",
                            "cashEquivalentCouponPrice": "decimal",
                            "sysGold": "decimal",
                        }
                    ]
                }
            ),
            model=QueryChargeItemBillResponse,
        )

    def query_cost_share_bill(self, request, config=None):
        """
        query_cost_share_bill

        :param request: Request entity containing all parameters
        :type request: FinanceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryCostShareBillResponse data
        :rtype: QueryCostShareBillResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            FinanceClient.VERSION_V1,
            FinanceClient.CONSTANT_BILL,
            FinanceClient.CONSTANT_SHARE,
            FinanceClient.CONSTANT_BILL,
        )
        headers = None
        params = {}
        if request.month is not None:
            params['month'] = request.month
        if request.start_day is not None:
            params['startDay'] = request.start_day
        if request.end_day is not None:
            params['endDay'] = request.end_day
        if request.query_account_id is not None:
            params['queryAccountId'] = request.query_account_id
        if request.product_type is not None:
            params['productType'] = request.product_type
        if request.service_type is not None:
            params['serviceType'] = request.service_type
        if request.show_deduct_price is not None:
            params['showDeductPrice'] = request.show_deduct_price
        if request.show_controversial is not None:
            params['showControversial'] = request.show_controversial
        if request.display_system_unit is not None:
            params['displaySystemUnit'] = request.display_system_unit
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            params=params,
            config=merged_config,
            body_parser=_decimal_utils.response_parser(
                {
                    "bills": [
                        {
                            "price": "decimal",
                            "financePrice": "decimal",
                            "catalogPrice": "decimal",
                            "couponPrice": "decimal",
                            "discountCouponPrice": "decimal",
                            "cashEquivalentCouponPrice": "decimal",
                            "discountPrice": "decimal",
                            "sysGoldPrice": "decimal",
                            "sharePrice": "decimal",
                            "shareFinancePrice": "decimal",
                            "shareCatalogPrice": "decimal",
                            "sharePromotionPrice": "decimal",
                            "shareCouponPrice": "decimal",
                            "shareDiscountCouponPrice": "decimal",
                            "shareCashEquivalentCouponPrice": "decimal",
                            "shareDiscountPrice": "decimal",
                            "shareSysGoldPrice": "decimal",
                            "shareAmount": "decimal",
                            "deductPackageFinancePrice": "decimal",
                            "deductShareFinancePrice": "decimal",
                            "deductShareCouponPrice": "decimal",
                            "deductShareDiscountCouponPrice": "decimal",
                            "deductShareCashEquivalentCouponPrice": "decimal",
                            "deductShareDiscountPrice": "decimal",
                        }
                    ]
                }
            ),
            model=QueryCostShareBillResponse,
        )

    def query_cost_split_bill(self, request, config=None):
        """
        query_cost_split_bill

        :param request: Request entity containing all parameters
        :type request: FinanceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryCostSplitBillResponse data
        :rtype: QueryCostSplitBillResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            FinanceClient.VERSION_V1,
            FinanceClient.CONSTANT_BILL,
            FinanceClient.CONSTANT_COST,
            FinanceClient.CONSTANT_SPLIT,
            FinanceClient.CONSTANT_BILL,
            FinanceClient.CONSTANT_LIST,
        )
        headers = None
        params = {}
        if request.month is not None:
            params['month'] = request.month
        if request.start_day is not None:
            params['startDay'] = request.start_day
        if request.end_day is not None:
            params['endDay'] = request.end_day
        if request.query_account_id is not None:
            params['queryAccountId'] = request.query_account_id
        if request.product_type is not None:
            params['productType'] = request.product_type
        if request.service_type is not None:
            params['serviceType'] = request.service_type
        if request.instance_id is not None:
            params['instanceId'] = request.instance_id
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            params=params,
            config=merged_config,
            body_parser=_decimal_utils.response_parser(
                {
                    "$shape": {
                        "bills": [
                            {
                                "originPrice": "decimal",
                                "promotionPrice": "decimal",
                                "catalogPrice": "decimal",
                                "financePrice": "decimal",
                                "cash": "decimal",
                                "rebate": "decimal",
                                "creditCost": "decimal",
                                "creditRefund": "decimal",
                                "creditRefundDeduct": "decimal",
                                "debt": "decimal",
                                "noPaidPrice": "decimal",
                                "couponPrice": "decimal",
                                "discountCouponPrice": "decimal",
                                "discountPrice": "decimal",
                                "cashEquivalentCouponPrice": "decimal",
                                "sysGold": "decimal",
                                "unconfirmPrice": "decimal",
                                "deductPrice": "decimal",
                                "deductCash": "decimal",
                                "deductRebate": "decimal",
                                "deductCreditCost": "decimal",
                                "deductCouponPrice": "decimal",
                                "deductDiscountCouponPrice": "decimal",
                                "deductDiscountPrice": "decimal",
                                "deductCashEquivalentCouponPrice": "decimal",
                                "savingPlanDeductPrice": "decimal",
                                "items": [
                                    {
                                        "originPrice": "decimal",
                                        "promotionPrice": "decimal",
                                        "catalogPrice": "decimal",
                                        "financePrice": "decimal",
                                        "cash": "decimal",
                                        "rebate": "decimal",
                                        "creditCost": "decimal",
                                        "creditRefund": "decimal",
                                        "creditRefundDeduct": "decimal",
                                        "debt": "decimal",
                                        "noPaidPrice": "decimal",
                                        "couponPrice": "decimal",
                                        "discountCouponPrice": "decimal",
                                        "discountPrice": "decimal",
                                        "cashEquivalentCouponPrice": "decimal",
                                        "sysGold": "decimal",
                                        "unconfirmPrice": "decimal",
                                        "deductPrice": "decimal",
                                        "deductCash": "decimal",
                                        "deductRebate": "decimal",
                                        "deductCreditCost": "decimal",
                                        "deductCouponPrice": "decimal",
                                        "deductDiscountCouponPrice": "decimal",
                                        "deductDiscountPrice": "decimal",
                                        "deductCashEquivalentCouponPrice": "decimal",
                                        "savingPlanDeductPrice": "decimal",
                                        "items": [{"$ref": "m0"}],
                                    }
                                ],
                            }
                        ]
                    },
                    "$defs": {
                        "m0": {
                            "originPrice": "decimal",
                            "promotionPrice": "decimal",
                            "catalogPrice": "decimal",
                            "financePrice": "decimal",
                            "cash": "decimal",
                            "rebate": "decimal",
                            "creditCost": "decimal",
                            "creditRefund": "decimal",
                            "creditRefundDeduct": "decimal",
                            "debt": "decimal",
                            "noPaidPrice": "decimal",
                            "couponPrice": "decimal",
                            "discountCouponPrice": "decimal",
                            "discountPrice": "decimal",
                            "cashEquivalentCouponPrice": "decimal",
                            "sysGold": "decimal",
                            "unconfirmPrice": "decimal",
                            "deductPrice": "decimal",
                            "deductCash": "decimal",
                            "deductRebate": "decimal",
                            "deductCreditCost": "decimal",
                            "deductCouponPrice": "decimal",
                            "deductDiscountCouponPrice": "decimal",
                            "deductDiscountPrice": "decimal",
                            "deductCashEquivalentCouponPrice": "decimal",
                            "savingPlanDeductPrice": "decimal",
                            "items": [{"$ref": "m0"}],
                        }
                    },
                }
            ),
            model=QueryCostSplitBillResponse,
        )

    def query_monthly_product_bill(self, request, config=None):
        """
        query_monthly_product_bill

        :param request: Request entity containing all parameters
        :type request: FinanceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryMonthlyProductBillResponse data
        :rtype: QueryMonthlyProductBillResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            FinanceClient.VERSION_V1,
            FinanceClient.CONSTANT_BILL,
            FinanceClient.CONSTANT_MONTH,
            FinanceClient.CONSTANT_SUMMARY,
        )
        headers = None
        params = {}
        if request.bill_month is not None:
            params['billMonth'] = request.bill_month
        if request.start_day is not None:
            params['startDay'] = request.start_day
        if request.end_day is not None:
            params['endDay'] = request.end_day
        if request.service_type is not None:
            params['serviceType'] = request.service_type
        if request.product_type is not None:
            params['productType'] = request.product_type
        if request.query_account_id is not None:
            params['queryAccountId'] = request.query_account_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            params=params,
            config=merged_config,
            body_parser=_decimal_utils.response_parser(
                {
                    "$shape": {
                        "data": {
                            "originPrice": "decimal",
                            "promotionPrice": "decimal",
                            "catalogPrice": "decimal",
                            "financePrice": "decimal",
                            "cash": "decimal",
                            "rebate": "decimal",
                            "creditCost": "decimal",
                            "creditRefund": "decimal",
                            "creditRefundDeduct": "decimal",
                            "debt": "decimal",
                            "noPaidPrice": "decimal",
                            "couponPrice": "decimal",
                            "discountCouponPrice": "decimal",
                            "discountPrice": "decimal",
                            "cashEquivalentCouponPrice": "decimal",
                            "sysGold": "decimal",
                            "unconfirmPrice": "decimal",
                            "deductPrice": "decimal",
                            "deductCash": "decimal",
                            "deductRebate": "decimal",
                            "deductCreditCost": "decimal",
                            "deductCouponPrice": "decimal",
                            "deductDiscountCouponPrice": "decimal",
                            "deductDiscountPrice": "decimal",
                            "deductCashEquivalentCouponPrice": "decimal",
                            "savingPlanDeductPrice": "decimal",
                            "items": [{"$ref": "m0"}],
                        }
                    },
                    "$defs": {
                        "m0": {
                            "originPrice": "decimal",
                            "promotionPrice": "decimal",
                            "catalogPrice": "decimal",
                            "financePrice": "decimal",
                            "cash": "decimal",
                            "rebate": "decimal",
                            "creditCost": "decimal",
                            "creditRefund": "decimal",
                            "creditRefundDeduct": "decimal",
                            "debt": "decimal",
                            "noPaidPrice": "decimal",
                            "couponPrice": "decimal",
                            "discountCouponPrice": "decimal",
                            "discountPrice": "decimal",
                            "cashEquivalentCouponPrice": "decimal",
                            "sysGold": "decimal",
                            "unconfirmPrice": "decimal",
                            "deductPrice": "decimal",
                            "deductCash": "decimal",
                            "deductRebate": "decimal",
                            "deductCreditCost": "decimal",
                            "deductCouponPrice": "decimal",
                            "deductDiscountCouponPrice": "decimal",
                            "deductDiscountPrice": "decimal",
                            "deductCashEquivalentCouponPrice": "decimal",
                            "savingPlanDeductPrice": "decimal",
                            "items": [{"$ref": "m0"}],
                        }
                    },
                }
            ),
            model=QueryMonthlyProductBillResponse,
        )

    def query_resource_month_bill(self, request, config=None):
        """
        query_resource_month_bill

        :param request: Request entity containing all parameters
        :type request: FinanceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryResourceMonthBillResponse data
        :rtype: QueryResourceMonthBillResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            FinanceClient.VERSION_V1,
            FinanceClient.CONSTANT_BILL,
            FinanceClient.CONSTANT_RESOURCE,
            FinanceClient.CONSTANT_MONTH,
        )
        headers = None
        params = {}
        if request.product_type is not None:
            params['productType'] = request.product_type
        if request.month is not None:
            params['month'] = request.month
        if request.begin_time is not None:
            params['beginTime'] = request.begin_time
        if request.end_time is not None:
            params['endTime'] = request.end_time
        if request.granularity is not None:
            params['granularity'] = request.granularity
        if request.service_type is not None:
            params['serviceType'] = request.service_type
        if request.instance_id is not None:
            params['instanceId'] = request.instance_id
        if request.query_account_id is not None:
            params['queryAccountId'] = request.query_account_id
        if request.show_controversial is not None:
            params['showControversial'] = request.show_controversial
        if request.display_system_unit is not None:
            params['displaySystemUnit'] = request.display_system_unit
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            params=params,
            config=merged_config,
            body_parser=_decimal_utils.response_parser(
                {
                    "bills": [
                        {
                            "tex": "decimal",
                            "catalogPrice": "decimal",
                            "promotionPrice": "decimal",
                            "originPrice": "decimal",
                            "financePrice": "decimal",
                            "cash": "decimal",
                            "rebate": "decimal",
                            "creditCost": "decimal",
                            "creditRefund": "decimal",
                            "debt": "decimal",
                            "noPaidPrice": "decimal",
                            "couponPrice": "decimal",
                            "discountCouponPrice": "decimal",
                            "discountPrice": "decimal",
                            "sysGold": "decimal",
                        }
                    ]
                }
            ),
            model=QueryResourceMonthBillResponse,
        )

    def _merge_config(self, config=None):
        """
        :param config:
        :type config: baiducloud_python_sdk_core.BceClientConfiguration
        """
        if config is None:
            return self.config
        else:
            new_config = copy.copy(self.config)
            new_config.merge_non_none_values(config)
            return new_config

    def _send_request(
        self, http_method, path, body=None, headers=None, params=None, config=None, body_parser=None, model=None
    ):
        """
        Send an HTTP request to the service endpoint.

        :param http_method: HTTP method (GET, POST, PUT, DELETE, etc.)
        :type http_method: bytes
        :param path: Request path
        :type path: bytes
        :param body: Optional request body
        :type body: str or bytes
        :param headers: Optional HTTP headers
        :type headers: dict
        :param params: Optional query parameters
        :type params: dict
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration
        :param body_parser: Optional custom body parser function
        :type body_parser: callable
        :param model: Optional response model class for deserialization
        :type model: class

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network connection failure, SSL errors, etc.)
        :raises BceServerError: Server returned error response
        """
        config = self._merge_config(config)
        if body_parser is None:
            body_parser = handler.parse_json
        if headers is None:
            headers = {b'Accept': b'*/*', b'Content-Type': b'application/json;charset=utf-8'}
        sign_fn, params = self._choose_signer(config, params)
        return bce_http_client.send_request(
            config, sign_fn, [handler.parse_error, body_parser], http_method, path, body, headers, params, model=model
        )
