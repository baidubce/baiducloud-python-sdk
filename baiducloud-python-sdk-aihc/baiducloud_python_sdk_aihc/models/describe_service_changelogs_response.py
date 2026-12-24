"""
Response model for DescribeServiceChangelogsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_aihc.models.service_change_record import ServiceChangeRecord


class DescribeServiceChangelogsResponse(BceResponse):
    """
    DescribeServiceChangelogsResponse
    """

    def __init__(
        self,
        request_id=None,
        change_logs=None,
        total_count=None,
        page_number=None,
        page_size=None,
        order_by=None,
        order=None,
    ):
        """
        Initialize DescribeServiceChangelogsResponse response.

        :param request_id: 请求唯一标识
        :type request_id: str (optional)

        :param change_logs: 记录列表
        :type change_logs: List[ServiceChangeRecord] (optional)

        :param total_count: 符合changeType等本次过滤条件的变更记录总数
        :type total_count: int (optional)

        :param page_number: 从 1 开始
        :type page_number: int (optional)

        :param page_size: 分页大小，默认为10
        :type page_size: int (optional)

        :param order_by: 传入排序时为createdAt；请求未传排序参数时为空字符串
        :type order_by: str (optional)

        :param order: 传入排序时回显asc或desc；请求未传排序参数时为空字符串
        :type order: str (optional)
        """
        super().__init__()
        self.request_id = request_id
        self.change_logs = change_logs
        self.total_count = total_count
        self.page_number = page_number
        self.page_size = page_size
        self.order_by = order_by
        self.order = order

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
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.change_logs is not None:
            result['changeLogs'] = [i.to_dict() for i in self.change_logs]
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.page_number is not None:
            result['pageNumber'] = self.page_number
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.order is not None:
            result['order'] = self.order
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeServiceChangelogsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('changeLogs') is not None:
            self.change_logs = [ServiceChangeRecord().from_dict(i) for i in m.get('changeLogs')]
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        return self
