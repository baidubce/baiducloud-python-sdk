"""
LogConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class LogConf(AbstractModel):
    """
    LogConf
    """

    def __init__(self, persistent=None):
        """
        Initialize LogConf instance.

        :param persistent: 选填。是否开启日志持久化，开启后将持久化容器标准输出日志
        :type persistent: bool (optional)
        """
        super().__init__()
        self.persistent = persistent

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
        if self.persistent is not None:
            result['persistent'] = self.persistent
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: LogConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('persistent') is not None:
            self.persistent = m.get('persistent')
        return self
