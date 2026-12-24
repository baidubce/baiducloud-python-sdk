"""
HostPathConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class HostPathConfig(AbstractModel):
    """
    HostPathConfig
    """

    def __init__(self, source_path=None):
        """
        Initialize HostPathConfig instance.

        :param source_path: 必填。节点上的源路径
        :type source_path: str (optional)
        """
        super().__init__()
        self.source_path = source_path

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
        if self.source_path is not None:
            result['sourcePath'] = self.source_path
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: HostPathConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourcePath') is not None:
            self.source_path = m.get('sourcePath')
        return self
