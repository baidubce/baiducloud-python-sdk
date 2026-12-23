"""
Response model for GetClusterAccessEndpointsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_rabbitmq.models.access_endpoint import AccessEndpoint


class GetClusterAccessEndpointsResponse(BceResponse):
    """
    GetClusterAccessEndpointsResponse
    """

    def __init__(self, access_endpoints=None):
        """
        Initialize GetClusterAccessEndpointsResponse response.

        :param access_endpoints: 集群的接入点列表。新建集群的接入点尚未就绪时，可能返回空数组，请稍后重试。
        :type access_endpoints: List[AccessEndpoint] (optional)
        """
        super().__init__()
        self.access_endpoints = access_endpoints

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
        if self.access_endpoints is not None:
            result['accessEndpoints'] = [i.to_dict() for i in self.access_endpoints]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetClusterAccessEndpointsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('accessEndpoints') is not None:
            self.access_endpoints = [AccessEndpoint().from_dict(i) for i in m.get('accessEndpoints')]
        return self
