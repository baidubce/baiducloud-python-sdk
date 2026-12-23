"""
Response model for QueryChargeItemBillResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_finance.models.resource_charge_item_bill import ResourceChargeItemBill


class QueryChargeItemBillResponse(BceResponse):
    """
    QueryChargeItemBillResponse
    """

    def __init__(
        self,
        bill_month=None,
        begin_time=None,
        end_time=None,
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
        Initialize QueryChargeItemBillResponse response.

        :param bill_month: 按月查询账单所属月份，格式yyyy-MM，例：2019-02
        :type bill_month: str (optional)

        :param begin_time: 按天查询账单所属时间区间最早时间，格式yyyy-MM-dd hh:mm:ss，例：2019-02-01 00:00:00
        :type begin_time: str (optional)

        :param end_time: 按天查询账单所属时间区间最晚时间，格式yyyy-MM-dd hh:mm:ss，例：2019-02-01 00:00:00
        :type end_time: str (optional)

        :param account_id: 当前账户不是财务圈子账户时，返回当前账户accountId；是财务圈子账户时，返回当前账户主账户的accountId
        :type account_id: str (optional)

        :param login_name: 当前账户不是财务圈子账户时，返回当前账户的登录名；是财务圈子账户时，返回当前账户主账户的登录名
        :type login_name: str (optional)

        :param sub_account_id: 当前账户不是财务圈子账户时，返回\"/\"；是财务圈子账户时，返回当前账户的accountId
        :type sub_account_id: str (optional)

        :param sub_login_name: 当前账户不是财务圈子账户时，返回\"/\"；是财务圈子账户时，返回当前账户的登录名
        :type sub_login_name: str (optional)

        :param ou_name: 当前账户不是财务圈子账户时，返回\"/\"；是财务圈子账户时，返回当前账户所在组织单元的单元名
        :type ou_name: str (optional)

        :param page_no: 分页查询编号
        :type page_no: int (optional)

        :param page_size: 分页查询分页大小
        :type page_size: int (optional)

        :param total_count: 当前查询条件总条目
        :type total_count: int (optional)

        :param bills: 资源计费项账单列表
        :type bills: List[ResourceChargeItemBill] (optional)
        """
        super().__init__()
        self.bill_month = bill_month
        self.begin_time = begin_time
        self.end_time = end_time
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
        if self.begin_time is not None:
            result['beginTime'] = self.begin_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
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
        :rtype: QueryChargeItemBillResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('billMonth') is not None:
            self.bill_month = m.get('billMonth')
        if m.get('beginTime') is not None:
            self.begin_time = m.get('beginTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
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
            self.bills = [ResourceChargeItemBill().from_dict(i) for i in m.get('bills')]
        return self
