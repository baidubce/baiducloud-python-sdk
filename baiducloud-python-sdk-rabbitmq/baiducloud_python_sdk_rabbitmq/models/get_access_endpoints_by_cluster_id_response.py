"""
Request entity for GetAccessEndpointsByClusterIdResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GetAccessEndpointsByClusterIdResponse(BceResponse):
    """
    GetAccessEndpointsByClusterIdResponse
    """

    def __init__(self, access_endpoints=None):
        """
        Initialize GetAccessEndpointsByClusterIdResponse response.

        :param access_endpoints: 集群的接入点列表。新建集群尚未生成认证信息时返回空数组。
        :type access_endpoints: List[object] (optional)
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
            result['accessEndpoints'] = self.access_endpoints
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetAccessEndpointsByClusterIdResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('accessEndpoints') is not None:
            self.access_endpoints = m.get('accessEndpoints')
        return self
