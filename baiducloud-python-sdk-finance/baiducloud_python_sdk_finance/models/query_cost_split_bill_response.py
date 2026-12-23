"""
Response model for QueryCostSplitBillResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_finance.models.split_bill import SplitBill


class QueryCostSplitBillResponse(BceResponse):
    """
    QueryCostSplitBillResponse
    """

    def __init__(
        self,
        bill_month=None,
        account_id=None,
        login_name=None,
        sub_account_id=None,
        sub_login_name=None,
        ou_name=None,
        page_no=None,
        page_size=None,
        total_count=None,
        bills=None,
    ):
        """
        Initialize QueryCostSplitBillResponse response.

        :param bill_month: 按月查询时的账单所属月份，格式为 yyyy-MM。
        :type bill_month: str (optional)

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

        :param page_no: 当前页码。
        :type page_no: int (optional)

        :param page_size: 每页最大条数。
        :type page_size: int (optional)

        :param total_count: 符合查询条件的总条数。
        :type total_count: int (optional)

        :param bills: 成本拆分明细，包含源资源和拆分后的实例信息。
        :type bills: List[SplitBill] (optional)
        """
        super().__init__()
        self.bill_month = bill_month
        self.account_id = account_id
        self.login_name = login_name
        self.sub_account_id = sub_account_id
        self.sub_login_name = sub_login_name
        self.ou_name = ou_name
        self.page_no = page_no
        self.page_size = page_size
        self.total_count = total_count
        self.bills = bills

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
        if self.bill_month is not None:
            result['billMonth'] = self.bill_month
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
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.bills is not None:
            result['bills'] = [i.to_dict() for i in self.bills]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryCostSplitBillResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('billMonth') is not None:
            self.bill_month = m.get('billMonth')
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
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('bills') is not None:
            self.bills = [SplitBill().from_dict(i) for i in m.get('bills')]
        return self
