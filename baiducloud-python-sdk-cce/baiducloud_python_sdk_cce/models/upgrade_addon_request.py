"""
Request entity for UpgradeAddonRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpgradeAddonRequest(AbstractModel):
    """
    Request entity for UpgradeAddonRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, name, target_version=None, instance_name=None, params=None):
        """
        Initialize UpgradeAddonRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param name: 要升级的组件名称
        :type name: str (required)

        :param target_version: 升级的目标版本。通常不会使用到该字段，目标版本由后台自动决定
        :type target_version: str (optional)

        :param instance_name: 要升级的组件实例名称。仅在允许多实例部署的组件中，用于指定要升级的组件实例。通常不会使用到该字段
        :type instance_name: str (optional)

        :param params: 要在升级时同时更新的参数。通常不会使用到该字段
        :type params: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.name = name
        self.target_version = target_version
        self.instance_name = instance_name
        self.params = params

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
        if self.target_version is not None:
            result['targetVersion'] = self.target_version
        if self.instance_name is not None:
            result['instanceName'] = self.instance_name
        if self.params is not None:
            result['params'] = self.params
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpgradeAddonRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('targetVersion') is not None:
            self.target_version = m.get('targetVersion')
        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')
        if m.get('params') is not None:
            self.params = m.get('params')
        return self
