"""
Response model for GetClusterDetailResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_rabbitmq.models.cluster_detail import ClusterDetail


class GetClusterDetailResponse(BceResponse):
    """
    GetClusterDetailResponse
    """

    def __init__(self, cluster=None):
        """
        Initialize GetClusterDetailResponse response.

        :param cluster: cluster field
        :type cluster: ClusterDetail (optional)
        """
        super().__init__()
        self.cluster = cluster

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
        if self.cluster is not None:
            result['cluster'] = self.cluster.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetClusterDetailResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('cluster') is not None:
            self.cluster = ClusterDetail().from_dict(m.get('cluster'))
        return self
