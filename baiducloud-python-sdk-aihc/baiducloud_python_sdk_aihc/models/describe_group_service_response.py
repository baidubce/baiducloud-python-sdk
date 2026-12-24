"""
Response model for DescribeGroupServiceResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_aihc.models.service_group_detail import ServiceGroupDetail


class DescribeGroupServiceResponse(BceResponse):
    """
    DescribeGroupServiceResponse
    """

    def __init__(self, request_id=None, service_group=None):
        """
        Initialize DescribeGroupServiceResponse response.

        :param request_id: 唯一标识请求，用于日志排查
        :type request_id: str (optional)

        :param service_group: service_group field
        :type service_group: ServiceGroupDetail (optional)
        """
        super().__init__()
        self.request_id = request_id
        self.service_group = service_group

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
        if self.service_group is not None:
            result['serviceGroup'] = self.service_group.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeGroupServiceResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('serviceGroup') is not None:
            self.service_group = ServiceGroupDetail().from_dict(m.get('serviceGroup'))
        return self
