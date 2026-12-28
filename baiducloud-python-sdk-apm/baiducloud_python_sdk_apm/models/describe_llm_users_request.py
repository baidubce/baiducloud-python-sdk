"""
Request entity for DescribeLLMUsersRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.filter import Filter


class DescribeLLMUsersRequest(AbstractModel):
    """
    Request entity for DescribeLLMUsersRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, begin_datetime, end_datetime, filters=None, order_by=None, order=None, page_no=None, page_size=None
    ):
        """
        Initialize DescribeLLMUsersRequest request entity.

        :param begin_datetime: 查询开始时间，UTC，精确到秒，例如 2026-12-01T08:00:00Z。
        :type begin_datetime: str (required)

        :param end_datetime: 查询结束时间，UTC，格式与 beginDatetime 相同。建议晚于开始时间。
        :type end_datetime: str (required)

        :param filters: filters parameter
        :type filters: List[Filter] (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param order: 排序方向。asc 为升序，desc 为降序，默认 desc。
        :type order: str (optional)

        :param page_no: 页码，从 1 开始。未传或小于 1 时使用 1。
        :type page_no: int (optional)

        :param page_size: 每页条数，默认 20。小于 1 时使用 20，超过 100 时按 100 处理。
        :type page_size: int (optional)
        """
        super().__init__()
        self.begin_datetime = begin_datetime
        self.end_datetime = end_datetime
        self.filters = filters
        self.order_by = order_by
        self.order = order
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
        if self.begin_datetime is not None:
            result['beginDatetime'] = self.begin_datetime
        if self.end_datetime is not None:
            result['endDatetime'] = self.end_datetime
        if self.filters is not None:
            result['filters'] = [i.to_dict() for i in self.filters]
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.order is not None:
            result['order'] = self.order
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
        :rtype: DescribeLLMUsersRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('beginDatetime') is not None:
            self.begin_datetime = m.get('beginDatetime')
        if m.get('endDatetime') is not None:
            self.end_datetime = m.get('endDatetime')
        if m.get('filters') is not None:
            self.filters = [Filter().from_dict(i) for i in m.get('filters')]
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
