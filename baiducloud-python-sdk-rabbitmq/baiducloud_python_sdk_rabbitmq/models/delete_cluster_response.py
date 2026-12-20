"""
Request entity for DeleteClusterResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DeleteClusterResponse(BceResponse):
    """
    DeleteClusterResponse
    """

    def __init__(self, cluster_id=None):
        """
        Initialize DeleteClusterResponse response.

        :param cluster_id: 已受理删除请求的集群 ID，与请求路径中的 ID 一致。
        :type cluster_id: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id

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
        if self.cluster_id is not None:
            result['clusterId'] = self.cluster_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeleteClusterResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')
        return self
