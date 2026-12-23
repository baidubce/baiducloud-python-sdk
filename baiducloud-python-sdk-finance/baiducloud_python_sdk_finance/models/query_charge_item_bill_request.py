"""
Request entity for QueryChargeItemBillRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryChargeItemBillRequest(AbstractModel):
    """
    Request entity for QueryChargeItemBillRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        bill_month=None,
        begin_time=None,
        end_time=None,
        service_type=None,
        query_account_id=None,
        page_no=None,
        page_size=None,
    ):
        """
        Initialize QueryChargeItemBillRequest request entity.

        :param bill_month: 按月查询账单所属月份，格式yyyy-MM，例：2019-02
        :type bill_month: str (optional)

        :param begin_time: 按天查询账单所属时间区间最早时间，格式yyyy-MM-dd，例：2019-02-01
        :type begin_time: str (optional)

        :param end_time: end_time parameter
        :type end_time: str (optional)

        :param service_type: 产品类型，例：BCC，BOS等
        :type service_type: str (optional)

        :param query_account_id: 查询账户ID，企业组织/虚商的主账户可以查询加入财务圈的子账户账单，其他查询场景会提示AccessDenied
        :type query_account_id: str (optional)

        :param page_no: 分页查询的页数，默认为1
        :type page_no: int (optional)

        :param page_size: 每页包含的最大数量，最大数量不超过100，缺省值为100。
        :type page_size: int (optional)
        """
        super().__init__()
        self.bill_month = bill_month
        self.begin_time = begin_time
        self.end_time = end_time
        self.service_type = service_type
        self.query_account_id = query_account_id
        self.page_no = page_no
        self.page_size = page_size

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.bill_month is not None:
            result['billMonth'] = self.bill_month
        if self.begin_time is not None:
            result['beginTime'] = self.begin_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.service_type is not None:
            result['serviceType'] = self.service_type
        if self.query_account_id is not None:
            result['queryAccountId'] = self.query_account_id
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryChargeItemBillRequest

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
        if m.get('serviceType') is not None:
            self.service_type = m.get('serviceType')
        if m.get('queryAccountId') is not None:
            self.query_account_id = m.get('queryAccountId')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
