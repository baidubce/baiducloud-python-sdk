"""
Request entity for SwitchClusterPublicAccessRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SwitchClusterPublicAccessRequest(AbstractModel):
    """
    Request entity for SwitchClusterPublicAccessRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, public_access_enabled):
        """
        Initialize SwitchClusterPublicAccessRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param public_access_enabled: 是否开启公网访问。`true` 表示开启，`false` 表示关闭。
        :type public_access_enabled: bool (required)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.public_access_enabled = public_access_enabled

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.public_access_enabled is not None:
            result['publicAccessEnabled'] = self.public_access_enabled
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SwitchClusterPublicAccessRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')
        if m.get('publicAccessEnabled') is not None:
            self.public_access_enabled = m.get('publicAccessEnabled')
        return self
