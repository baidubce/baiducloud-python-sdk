"""
CreateClusterOptions information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateClusterOptions(AbstractModel):
    """
    CreateClusterOptions
    """

    def __init__(self, skip_network_check=None):
        """
        Initialize CreateClusterOptions instance.

        :param skip_network_check: 是否强行跳过容器网络的检查
        :type skip_network_check: bool (optional)
        """
        super().__init__()
        self.skip_network_check = skip_network_check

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
        if self.skip_network_check is not None:
            result['skipNetworkCheck'] = self.skip_network_check
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateClusterOptions

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('skipNetworkCheck') is not None:
            self.skip_network_check = m.get('skipNetworkCheck')
        return self
