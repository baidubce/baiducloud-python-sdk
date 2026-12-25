"""
ClusterIPCIDRConflict information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.conflict_container_cidr import ConflictContainerCIDR

from baiducloud_python_sdk_cce.models.conflict_node_cidr import ConflictNodeCIDR


class ClusterIPCIDRConflict(AbstractModel):
    """
    ClusterIPCIDRConflict
    """

    def __init__(self, conflict_container_cidr=None, conflict_node_cidr=None, conflict_type=None):
        """
        Initialize ClusterIPCIDRConflict instance.

        :param conflict_container_cidr: conflict_container_cidr attribute
        :type conflict_container_cidr: ConflictContainerCIDR (optional)

        :param conflict_node_cidr: conflict_node_cidr attribute
        :type conflict_node_cidr: ConflictNodeCIDR (optional)

        :param conflict_type: conflict_type attribute
        :type conflict_type: str (optional)
        """
        super().__init__()
        self.conflict_container_cidr = conflict_container_cidr
        self.conflict_node_cidr = conflict_node_cidr
        self.conflict_type = conflict_type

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
        if self.conflict_container_cidr is not None:
            result['conflictContainerCIDR'] = self.conflict_container_cidr.to_dict()
        if self.conflict_node_cidr is not None:
            result['conflictNodeCIDR'] = self.conflict_node_cidr.to_dict()
        if self.conflict_type is not None:
            result['conflictType'] = self.conflict_type
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ClusterIPCIDRConflict

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('conflictContainerCIDR') is not None:
            self.conflict_container_cidr = ConflictContainerCIDR().from_dict(m.get('conflictContainerCIDR'))
        if m.get('conflictNodeCIDR') is not None:
            self.conflict_node_cidr = ConflictNodeCIDR().from_dict(m.get('conflictNodeCIDR'))
        if m.get('conflictType') is not None:
            self.conflict_type = m.get('conflictType')
        return self
