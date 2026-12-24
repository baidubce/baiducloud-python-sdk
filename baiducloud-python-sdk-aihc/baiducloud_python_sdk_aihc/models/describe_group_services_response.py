"""
Response model for DescribeGroupServicesResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_aihc.models.service_group_brief import ServiceGroupBrief


class DescribeGroupServicesResponse(BceResponse):
    """
    DescribeGroupServicesResponse
    """

    def __init__(self, request_id=None, total_count=None, page_number=None, page_size=None, service_groups=None):
        """
        Initialize DescribeGroupServicesResponse response.

        :param request_id: 唯一标识请求，用于日志排查
        :type request_id: str (optional)

        :param total_count: 符合条件的服务组总数
        :type total_count: int (optional)

        :param page_number: 本次请求的页码
        :type page_number: int (optional)

        :param page_size: 本次请求的每页条数
        :type page_size: int (optional)

        :param service_groups: 服务组列表
        :type service_groups: List[ServiceGroupBrief] (optional)
        """
        super().__init__()
        self.request_id = request_id
        self.total_count = total_count
        self.page_number = page_number
        self.page_size = page_size
        self.service_groups = service_groups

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
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.page_number is not None:
            result['pageNumber'] = self.page_number
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.service_groups is not None:
            result['serviceGroups'] = [i.to_dict() for i in self.service_groups]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeGroupServicesResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('serviceGroups') is not None:
            self.service_groups = [ServiceGroupBrief().from_dict(i) for i in m.get('serviceGroups')]
        return self
