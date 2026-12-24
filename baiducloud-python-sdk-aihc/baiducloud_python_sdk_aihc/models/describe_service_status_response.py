"""
Response model for DescribeServiceStatusResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_aihc.models.service_brief_stat import ServiceBriefStat


class DescribeServiceStatusResponse(BceResponse):
    """
    DescribeServiceStatusResponse
    """

    def __init__(self, service=None, request_id=None):
        """
        Initialize DescribeServiceStatusResponse response.

        :param service: 服务的状态，map的key对应serviceId，value为应用的状态信息
        :type service: Dict[str, ServiceBriefStat] (optional)

        :param request_id: 唯一标识
        :type request_id: str (optional)
        """
        super().__init__()
        self.service = service
        self.request_id = request_id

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
        if self.service is not None:
            result['service'] = {k: v.to_dict() for k, v in self.service.items()}
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeServiceStatusResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('service') is not None:
            self.service = {k: ServiceBriefStat().from_dict(v) for k, v in m.get('service').items()}
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self
