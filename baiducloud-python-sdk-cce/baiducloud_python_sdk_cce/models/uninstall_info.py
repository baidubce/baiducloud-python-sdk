"""
UninstallInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UninstallInfo(AbstractModel):
    """
    UninstallInfo
    """

    def __init__(self, allow_uninstall=None, message=None):
        """
        Initialize UninstallInfo instance.

        :param allow_uninstall: 组件是否允许卸载
        :type allow_uninstall: str (optional)

        :param message: 如果不允许卸载，该字段为原因
        :type message: str (optional)
        """
        super().__init__()
        self.allow_uninstall = allow_uninstall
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
        if self.allow_uninstall is not None:
            result['allowUninstall'] = self.allow_uninstall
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
        :rtype: UninstallInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('allowUninstall') is not None:
            self.allow_uninstall = m.get('allowUninstall')
        if m.get('message') is not None:
            self.message = m.get('message')
        return self
