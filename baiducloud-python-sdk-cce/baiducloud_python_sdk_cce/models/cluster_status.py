"""
ClusterStatus information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.blb import BLB


class ClusterStatus(AbstractModel):
    """
    ClusterStatus
    """

    def __init__(self, cluster_blb=None, cluster_phase=None, node_num=None):
        """
        Initialize ClusterStatus instance.

        :param cluster_blb: cluster_blb attribute
        :type cluster_blb: BLB (optional)

        :param cluster_phase: cluster_phase attribute
        :type cluster_phase: str (optional)

        :param node_num: 节点数量
        :type node_num: int (optional)
        """
        super().__init__()
        self.cluster_blb = cluster_blb
        self.cluster_phase = cluster_phase
        self.node_num = node_num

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
        if self.cluster_blb is not None:
            result['clusterBLB'] = self.cluster_blb.to_dict()
        if self.cluster_phase is not None:
            result['clusterPhase'] = self.cluster_phase
        if self.node_num is not None:
            result['nodeNum'] = self.node_num
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ClusterStatus

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterBLB') is not None:
            self.cluster_blb = BLB().from_dict(m.get('clusterBLB'))
        if m.get('clusterPhase') is not None:
            self.cluster_phase = m.get('clusterPhase')
        if m.get('nodeNum') is not None:
            self.node_num = m.get('nodeNum')
        return self
