"""
DockerConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DockerConfig(AbstractModel):
    """
    DockerConfig
    """

    def __init__(
        self,
        docker_data_root=None,
        registry_mirrors=None,
        insecure_registries=None,
        docker_log_max_size=None,
        docker_log_max_file=None,
        docker_bip=None,
    ):
        """
        Initialize DockerConfig instance.

        :param docker_data_root: 自定义 docker 数据目录
        :type docker_data_root: str (optional)

        :param registry_mirrors: 自定义 RegistryMirrors
        :type registry_mirrors: List[str] (optional)

        :param insecure_registries: 自定义 InsecureRegistries
        :type insecure_registries: List[str] (optional)

        :param docker_log_max_size: docker日志大小，默认值为 20m
        :type docker_log_max_size: str (optional)

        :param docker_log_max_file: docker日志保留数，默认值为 10
        :type docker_log_max_file: str (optional)

        :param docker_bip: docker0网桥网段，默认值为 169.254.30.1/28
        :type docker_bip: str (optional)
        """
        super().__init__()
        self.docker_data_root = docker_data_root
        self.registry_mirrors = registry_mirrors
        self.insecure_registries = insecure_registries
        self.docker_log_max_size = docker_log_max_size
        self.docker_log_max_file = docker_log_max_file
        self.docker_bip = docker_bip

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
        if self.docker_data_root is not None:
            result['dockerDataRoot'] = self.docker_data_root
        if self.registry_mirrors is not None:
            result['registryMirrors'] = self.registry_mirrors
        if self.insecure_registries is not None:
            result['insecureRegistries'] = self.insecure_registries
        if self.docker_log_max_size is not None:
            result['dockerLogMaxSize'] = self.docker_log_max_size
        if self.docker_log_max_file is not None:
            result['dockerLogMaxFile'] = self.docker_log_max_file
        if self.docker_bip is not None:
            result['dockerBIP'] = self.docker_bip
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DockerConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dockerDataRoot') is not None:
            self.docker_data_root = m.get('dockerDataRoot')
        if m.get('registryMirrors') is not None:
            self.registry_mirrors = m.get('registryMirrors')
        if m.get('insecureRegistries') is not None:
            self.insecure_registries = m.get('insecureRegistries')
        if m.get('dockerLogMaxSize') is not None:
            self.docker_log_max_size = m.get('dockerLogMaxSize')
        if m.get('dockerLogMaxFile') is not None:
            self.docker_log_max_file = m.get('dockerLogMaxFile')
        if m.get('dockerBIP') is not None:
            self.docker_bip = m.get('dockerBIP')
        return self
