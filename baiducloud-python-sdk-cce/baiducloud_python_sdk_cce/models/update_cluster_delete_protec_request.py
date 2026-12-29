"""
Request entity for UpdateClusterDeleteProtecRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateClusterDeleteProtecRequest(AbstractModel):
    """
    Request entity for UpdateClusterDeleteProtecRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, forbid_delete):
        """
        Initialize UpdateClusterDeleteProtecRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param forbid_delete: 是否打开或关闭集群删除保护，true 为打开，false 为关闭
        :type forbid_delete: bool (required)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.forbid_delete = forbid_delete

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
        if self.forbid_delete is not None:
            result['forbidDelete'] = self.forbid_delete
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateClusterDeleteProtecRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('forbidDelete') is not None:
            self.forbid_delete = m.get('forbidDelete')
        return self
