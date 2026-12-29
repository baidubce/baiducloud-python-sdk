"""
MasterConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class MasterConfig(AbstractModel):
    """
    MasterConfig
    """

    def __init__(
        self,
        master_type=None,
        cluster_ha=None,
        cluster_blbvpc_subnet_id=None,
        managed_cluster_master_option=None,
        exposed_public=None,
    ):
        """
        Initialize MasterConfig instance.

        :param master_type:
        :type master_type: str (optional)

        :param cluster_ha:
        :type cluster_ha: int (optional)

        :param cluster_blbvpc_subnet_id:
        :type cluster_blbvpc_subnet_id: str (optional)

        :param managed_cluster_master_option:
        :type managed_cluster_master_option: object (optional)

        :param exposed_public: 是否对外暴露公网访问
        :type exposed_public: bool (optional)
        """
        super().__init__()
        self.master_type = master_type
        self.cluster_ha = cluster_ha
        self.cluster_blbvpc_subnet_id = cluster_blbvpc_subnet_id
        self.managed_cluster_master_option = managed_cluster_master_option
        self.exposed_public = exposed_public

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
        if self.master_type is not None:
            result['masterType'] = self.master_type
        if self.cluster_ha is not None:
            result['clusterHA'] = self.cluster_ha
        if self.cluster_blbvpc_subnet_id is not None:
            result['clusterBLBVPCSubnetID'] = self.cluster_blbvpc_subnet_id
        if self.managed_cluster_master_option is not None:
            result['managedClusterMasterOption'] = self.managed_cluster_master_option
        if self.exposed_public is not None:
            result['exposedPublic'] = self.exposed_public
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MasterConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('masterType') is not None:
            self.master_type = m.get('masterType')
        if m.get('clusterHA') is not None:
            self.cluster_ha = m.get('clusterHA')
        if m.get('clusterBLBVPCSubnetID') is not None:
            self.cluster_blbvpc_subnet_id = m.get('clusterBLBVPCSubnetID')
        if m.get('managedClusterMasterOption') is not None:
            self.managed_cluster_master_option = m.get('managedClusterMasterOption')
        if m.get('exposedPublic') is not None:
            self.exposed_public = m.get('exposedPublic')
        return self
