"""
ContainerdConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ContainerdConfig(AbstractModel):
    """
    ContainerdConfig
    """

    def __init__(self, data_root=None, registry_mirrors=None, insecure_registries=None):
        """
        Initialize ContainerdConfig instance.

        :param data_root: 自定义 containerd 数据目录
        :type data_root: str (optional)

        :param registry_mirrors: 自定义 RegistryMirrors
        :type registry_mirrors: List[str] (optional)

        :param insecure_registries: 自定义 InsecureRegistries
        :type insecure_registries: List[str] (optional)
        """
        super().__init__()
        self.data_root = data_root
        self.registry_mirrors = registry_mirrors
        self.insecure_registries = insecure_registries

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
        if self.data_root is not None:
            result['dataRoot'] = self.data_root
        if self.registry_mirrors is not None:
            result['registryMirrors'] = self.registry_mirrors
        if self.insecure_registries is not None:
            result['insecureRegistries'] = self.insecure_registries
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ContainerdConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dataRoot') is not None:
            self.data_root = m.get('dataRoot')
        if m.get('registryMirrors') is not None:
            self.registry_mirrors = m.get('registryMirrors')
        if m.get('insecureRegistries') is not None:
            self.insecure_registries = m.get('insecureRegistries')
        return self
