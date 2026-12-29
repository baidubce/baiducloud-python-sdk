"""
Response model for ListClustersResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cce.models.cluster_page import ClusterPage


class ListClustersResponse(BceResponse):
    """
    ListClustersResponse
    """

    def __init__(self, cluster_page=None, request_id=None):
        """
        Initialize ListClustersResponse response.

        :param cluster_page: cluster_page field
        :type cluster_page: ClusterPage (optional)

        :param request_id: 请求 ID，问题定位提供该 ID
        :type request_id: str (optional)
        """
        super().__init__()
        self.cluster_page = cluster_page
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
        if self.cluster_page is not None:
            result['clusterPage'] = self.cluster_page.to_dict()
        if self.request_id is not None:
            result['requestID'] = self.request_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListClustersResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterPage') is not None:
            self.cluster_page = ClusterPage().from_dict(m.get('clusterPage'))
        if m.get('requestID') is not None:
            self.request_id = m.get('requestID')
        return self
