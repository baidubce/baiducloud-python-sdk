"""
KataConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class KataConfig(AbstractModel):
    """
    KataConfig
    """

    def __init__(self, data_root=None):
        """
        Initialize KataConfig instance.

        :param data_root: 自定义 kata 数据目录
        :type data_root: str (optional)
        """
        super().__init__()
        self.data_root = data_root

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
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: KataConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dataRoot') is not None:
            self.data_root = m.get('dataRoot')
        return self
