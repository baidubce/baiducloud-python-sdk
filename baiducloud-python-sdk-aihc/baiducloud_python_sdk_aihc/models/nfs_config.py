"""
NFSConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class NFSConfig(AbstractModel):
    """
    NFSConfig
    """

    def __init__(self, server=None, path=None):
        """
        Initialize NFSConfig instance.

        :param server: 必填。NFS服务器地址
        :type server: str (optional)

        :param path: 选填。NFS源路径，须为绝对路径；空值归一为/，不允许NUL字符
        :type path: str (optional)
        """
        super().__init__()
        self.server = server
        self.path = path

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
        if self.server is not None:
            result['server'] = self.server
        if self.path is not None:
            result['path'] = self.path
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: NFSConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('server') is not None:
            self.server = m.get('server')
        if m.get('path') is not None:
            self.path = m.get('path')
        return self
