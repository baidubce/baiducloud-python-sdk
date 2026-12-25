"""
ContainerCIDRConflict information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.conflict_cluster import ConflictCluster

from baiducloud_python_sdk_cce.models.conflict_node_cidr import ConflictNodeCIDR

from baiducloud_python_sdk_cce.models.conflict_vpc_route import ConflictVPCRoute


class ContainerCIDRConflict(AbstractModel):
    """
    ContainerCIDRConflict
    """

    def __init__(self, conflict_cluster=None, conflict_node_cidr=None, conflict_type=None, conflict_vpc_route=None):
        """
        Initialize ContainerCIDRConflict instance.

        :param conflict_cluster: conflict_cluster attribute
        :type conflict_cluster: ConflictCluster (optional)

        :param conflict_node_cidr: conflict_node_cidr attribute
        :type conflict_node_cidr: ConflictNodeCIDR (optional)

        :param conflict_type: conflict_type attribute
        :type conflict_type: str (optional)

        :param conflict_vpc_route: conflict_vpc_route attribute
        :type conflict_vpc_route: ConflictVPCRoute (optional)
        """
        super().__init__()
        self.conflict_cluster = conflict_cluster
        self.conflict_node_cidr = conflict_node_cidr
        self.conflict_type = conflict_type
        self.conflict_vpc_route = conflict_vpc_route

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
        if self.conflict_cluster is not None:
            result['conflictCluster'] = self.conflict_cluster.to_dict()
        if self.conflict_node_cidr is not None:
            result['conflictNodeCIDR'] = self.conflict_node_cidr.to_dict()
        if self.conflict_type is not None:
            result['conflictType'] = self.conflict_type
        if self.conflict_vpc_route is not None:
            result['conflictVPCRoute'] = self.conflict_vpc_route.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ContainerCIDRConflict

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('conflictCluster') is not None:
            self.conflict_cluster = ConflictCluster().from_dict(m.get('conflictCluster'))
        if m.get('conflictNodeCIDR') is not None:
            self.conflict_node_cidr = ConflictNodeCIDR().from_dict(m.get('conflictNodeCIDR'))
        if m.get('conflictType') is not None:
            self.conflict_type = m.get('conflictType')
        if m.get('conflictVPCRoute') is not None:
            self.conflict_vpc_route = ConflictVPCRoute().from_dict(m.get('conflictVPCRoute'))
        return self
