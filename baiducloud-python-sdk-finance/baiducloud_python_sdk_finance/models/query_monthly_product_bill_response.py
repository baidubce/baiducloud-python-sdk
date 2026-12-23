"""
Response model for QueryMonthlyProductBillResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_finance.models.product_month_bill_item import ProductMonthBillItem


class QueryMonthlyProductBillResponse(BceResponse):
    """
    QueryMonthlyProductBillResponse
    """

    def __init__(
        self,
        bill_begin_time=None,
        bill_end_time=None,
        account_id=None,
        login_name=None,
        sub_account_id=None,
        sub_login_name=None,
        ou_name=None,
        data=None,
    ):
        """
        Initialize QueryMonthlyProductBillResponse response.

        :param bill_begin_time: 账单查询起始时间。按月查询返回当月起始日；按天区间查询返回所查区间起始日（yyyy-MM-dd）。
        :type bill_begin_time: str (optional)

        :param bill_end_time: 账单查询结束时间。按月查询返回当月结束日；按天区间查询返回所查区间结束日（yyyy-MM-dd）。
        :type bill_end_time: str (optional)

        :param account_id: 财务圈子账户返回所属主账户 ID；其他账户返回当前账户 ID。
        :type account_id: str (optional)

        :param login_name: 财务圈子账户返回所属主账户登录名；其他账户返回当前账户登录名。
        :type login_name: str (optional)

        :param sub_account_id: 财务圈子账户返回当前账户 ID；其他账户返回“/”。
        :type sub_account_id: str (optional)

        :param sub_login_name: 财务圈子账户返回当前账户登录名；其他账户返回“/”。
        :type sub_login_name: str (optional)

        :param ou_name: 财务圈子账户返回所在组织单元名称；其他账户返回“/”。
        :type ou_name: str (optional)

        :param data: data field
        :type data: ProductMonthBillItem (optional)
        """
        super().__init__()
        self.bill_begin_time = bill_begin_time
        self.bill_end_time = bill_end_time
        self.account_id = account_id
        self.login_name = login_name
        self.sub_account_id = sub_account_id
        self.sub_login_name = sub_login_name
        self.ou_name = ou_name
        self.data = data

    def to_json_string(self, **kwargs):
        """Serialize the response to JSON while preserving decimal precision.

        :param kwargs: Options forwarded to simplejson.dumps.
        :return: The JSON representation of the response.
        :rtype: str
        """
        import simplejson

        kwargs.setdefault('ensure_ascii', False)
        return simplejson.dumps(self.to_dict(), **kwargs)

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.bill_begin_time is not None:
            result['billBeginTime'] = self.bill_begin_time
        if self.bill_end_time is not None:
            result['billEndTime'] = self.bill_end_time
        if self.account_id is not None:
            result['accountId'] = self.account_id
        if self.login_name is not None:
            result['loginName'] = self.login_name
        if self.sub_account_id is not None:
            result['subAccountId'] = self.sub_account_id
        if self.sub_login_name is not None:
            result['subLoginName'] = self.sub_login_name
        if self.ou_name is not None:
            result['ouName'] = self.ou_name
        if self.data is not None:
            result['data'] = self.data.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryMonthlyProductBillResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('billBeginTime') is not None:
            self.bill_begin_time = m.get('billBeginTime')
        if m.get('billEndTime') is not None:
            self.bill_end_time = m.get('billEndTime')
        if m.get('accountId') is not None:
            self.account_id = m.get('accountId')
        if m.get('loginName') is not None:
            self.login_name = m.get('loginName')
        if m.get('subAccountId') is not None:
            self.sub_account_id = m.get('subAccountId')
        if m.get('subLoginName') is not None:
            self.sub_login_name = m.get('subLoginName')
        if m.get('ouName') is not None:
            self.ou_name = m.get('ouName')
        if m.get('data') is not None:
            self.data = ProductMonthBillItem().from_dict(m.get('data'))
        return self
