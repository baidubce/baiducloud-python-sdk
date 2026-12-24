"""
Response model for CreateServiceResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CreateServiceResponse(BceResponse):
    """
    CreateServiceResponse
    """

    def __init__(self, request_id=None, service_id=None):
        """
        Initialize CreateServiceResponse response.

        :param request_id: 标识唯一请求，用于日志排查，在body返回
        :type request_id: str (optional)

        :param service_id: 服务ID
        :type service_id: str (optional)
        """
        super().__init__()
        self.request_id = request_id
        self.service_id = service_id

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
        if self.service_id is not None:
            result['serviceId'] = self.service_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateServiceResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        return self
