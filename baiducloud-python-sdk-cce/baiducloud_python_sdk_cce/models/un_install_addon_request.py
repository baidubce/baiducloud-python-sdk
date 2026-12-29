"""
Request entity for UnInstallAddonRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UnInstallAddonRequest(AbstractModel):
    """
    Request entity for UnInstallAddonRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, name, instance_name=None):
        """
        Initialize UnInstallAddonRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param name: 要卸载的组件名称
        :type name: str (required)

        :param instance_name: 要卸载的组件实例名称。仅在允许多实例部署的组件中，用于指定要卸载的组件实例。通常不会使用到该字段
        :type instance_name: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.name = name
        self.instance_name = instance_name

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
        if self.name is not None:
            result['name'] = self.name
        if self.instance_name is not None:
            result['instanceName'] = self.instance_name
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UnInstallAddonRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')
        return self
