"""
Request entity for SwitchClusterPublicAccessResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class SwitchClusterPublicAccessResponse(BceResponse):
    """
    SwitchClusterPublicAccessResponse
    """

    def __init__(self, cluster_id=None, action_id=None):
        """
        Initialize SwitchClusterPublicAccessResponse response.

        :param cluster_id: 本次变更的集群 ID。
        :type cluster_id: str (optional)

        :param action_id: 切换公网任务的 ID。可传给[获取任务详情](../任务管理/获取任务详情.md)查询进度。
        :type action_id: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.action_id = action_id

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
        if self.action_id is not None:
            result['actionId'] = self.action_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SwitchClusterPublicAccessResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')
        if m.get('actionId') is not None:
            self.action_id = m.get('actionId')
        return self
