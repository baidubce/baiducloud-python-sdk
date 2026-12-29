"""
Request entity for InstallAddonRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InstallAddonRequest(AbstractModel):
    """
    Request entity for InstallAddonRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, name, params=None, version=None):
        """
        Initialize InstallAddonRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param name: 要安装的组件名称
        :type name: str (required)

        :param params: 组件安装参数。每个组件需要的参数不同，请参照【附录】部分。部分组件不需要设置安装参数
        :type params: str (optional)

        :param version: 要指定安装的组件版本。通常不需要设置该参数
        :type version: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.name = name
        self.params = params
        self.version = version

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
        if self.params is not None:
            result['params'] = self.params
        if self.version is not None:
            result['version'] = self.version
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstallAddonRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('params') is not None:
            self.params = m.get('params')
        if m.get('version') is not None:
            self.version = m.get('version')
        return self
