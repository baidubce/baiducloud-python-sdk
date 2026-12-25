"""
ConflictCluster information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ConflictCluster(AbstractModel):
    """
    ConflictCluster
    """

    def __init__(self, cluster_id=None, container_cidr=None):
        """
        Initialize ConflictCluster instance.

        :param cluster_id: 集群 ID。
        :type cluster_id: str (optional)

        :param container_cidr: 冲突的容器网段。
        :type container_cidr: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.container_cidr = container_cidr

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.cluster_id is not None:
            result['clusterID'] = self.cluster_id
        if self.container_cidr is not None:
            result['containerCIDR'] = self.container_cidr
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ConflictCluster

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('containerCIDR') is not None:
            self.container_cidr = m.get('containerCIDR')
        return self
