"""
InstallInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InstallInfo(AbstractModel):
    """
    InstallInfo
    """

    def __init__(self, allow_install=None, message=None):
        """
        Initialize InstallInfo instance.

        :param allow_install: 组件是否允许安装
        :type allow_install: str (optional)

        :param message: 如果不允许安装，该字段为原因
        :type message: str (optional)
        """
        super().__init__()
        self.allow_install = allow_install
        self.message = message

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
        if self.allow_install is not None:
            result['allowInstall'] = self.allow_install
        if self.message is not None:
            result['message'] = self.message
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstallInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('allowInstall') is not None:
            self.allow_install = m.get('allowInstall')
        if m.get('message') is not None:
            self.message = m.get('message')
        return self
