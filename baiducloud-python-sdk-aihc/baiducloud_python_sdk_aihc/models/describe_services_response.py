"""
Response model for DescribeServicesResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_aihc.models.service_brief_info import ServiceBriefInfo


class DescribeServicesResponse(BceResponse):
    """
    DescribeServicesResponse
    """

    def __init__(
        self,
        services=None,
        total_count=None,
        request_id=None,
        page_number=None,
        page_size=None,
        order_by=None,
        order=None,
    ):
        """
        Initialize DescribeServicesResponse response.

        :param services: 服务列表；无匹配服务时可能为null或空数组
        :type services: List[ServiceBriefInfo] (optional)

        :param total_count: 条目数
        :type total_count: int (optional)

        :param request_id: 唯一标识
        :type request_id: str (optional)

        :param page_number: 从 1 开始
        :type page_number: int (optional)

        :param page_size: 分页大小，默认为10
        :type page_size: int (optional)

        :param order_by: 暂时只支持创建时间createdAt
        :type order_by: str (optional)

        :param order: asc或desc；与orderBy同时填写或同时省略
        :type order: str (optional)
        """
        super().__init__()
        self.services = services
        self.total_count = total_count
        self.request_id = request_id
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
        if self.services is not None:
            result['services'] = [i.to_dict() for i in self.services]
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.request_id is not None:
            result['requestId'] = self.request_id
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
        :rtype: DescribeServicesResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('services') is not None:
            self.services = [ServiceBriefInfo().from_dict(i) for i in m.get('services')]
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        return self
