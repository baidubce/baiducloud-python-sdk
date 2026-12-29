"""
UpgradeInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpgradeInfo(AbstractModel):
    """
    UpgradeInfo
    """

    def __init__(self, allow_upgrade=None, next_version=None, message=None):
        """
        Initialize UpgradeInfo instance.

        :param allow_upgrade: 组件是否允许升级
        :type allow_upgrade: str (optional)

        :param next_version: 如果允许升级，其目标升级版本
        :type next_version: str (optional)

        :param message: 如果不允许升级，该字段为原因
        :type message: str (optional)
        """
        super().__init__()
        self.allow_upgrade = allow_upgrade
        self.next_version = next_version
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
        if self.allow_upgrade is not None:
            result['allowUpgrade'] = self.allow_upgrade
        if self.next_version is not None:
            result['nextVersion'] = self.next_version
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
        :rtype: UpgradeInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('allowUpgrade') is not None:
            self.allow_upgrade = m.get('allowUpgrade')
        if m.get('nextVersion') is not None:
            self.next_version = m.get('nextVersion')
        if m.get('message') is not None:
            self.message = m.get('message')
        return self
