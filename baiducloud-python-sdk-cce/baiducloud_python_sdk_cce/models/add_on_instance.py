"""
AddOnInstance information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.addon_instance_status import AddonInstanceStatus

from baiducloud_python_sdk_cce.models.uninstall_info import UninstallInfo

from baiducloud_python_sdk_cce.models.upgrade_info import UpgradeInfo

from baiducloud_python_sdk_cce.models.update_info import UpdateInfo


class AddOnInstance(AbstractModel):
    """
    AddOnInstance
    """

    def __init__(
        self,
        name=None,
        installed_version=None,
        params=None,
        status=None,
        uninstall_info=None,
        upgrade_info=None,
        update_info=None,
    ):
        """
        Initialize AddOnInstance instance.

        :param name: 组件名称
        :type name: str (optional)

        :param installed_version: 已安装组件的版本
        :type installed_version: str (optional)

        :param params: 组件的部署参数
        :type params: str (optional)

        :param status: status attribute
        :type status: AddonInstanceStatus (optional)

        :param uninstall_info: uninstall_info attribute
        :type uninstall_info: UninstallInfo (optional)

        :param upgrade_info: upgrade_info attribute
        :type upgrade_info: UpgradeInfo (optional)

        :param update_info: update_info attribute
        :type update_info: UpdateInfo (optional)
        """
        super().__init__()
        self.name = name
        self.installed_version = installed_version
        self.params = params
        self.status = status
        self.uninstall_info = uninstall_info
        self.upgrade_info = upgrade_info
        self.update_info = update_info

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
        if self.name is not None:
            result['name'] = self.name
        if self.installed_version is not None:
            result['installedVersion'] = self.installed_version
        if self.params is not None:
            result['params'] = self.params
        if self.status is not None:
            result['status'] = self.status.to_dict()
        if self.uninstall_info is not None:
            result['uninstallInfo'] = self.uninstall_info.to_dict()
        if self.upgrade_info is not None:
            result['upgradeInfo'] = self.upgrade_info.to_dict()
        if self.update_info is not None:
            result['updateInfo'] = self.update_info.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AddOnInstance

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('installedVersion') is not None:
            self.installed_version = m.get('installedVersion')
        if m.get('params') is not None:
            self.params = m.get('params')
        if m.get('status') is not None:
            self.status = AddonInstanceStatus().from_dict(m.get('status'))
        if m.get('uninstallInfo') is not None:
            self.uninstall_info = UninstallInfo().from_dict(m.get('uninstallInfo'))
        if m.get('upgradeInfo') is not None:
            self.upgrade_info = UpgradeInfo().from_dict(m.get('upgradeInfo'))
        if m.get('updateInfo') is not None:
            self.update_info = UpdateInfo().from_dict(m.get('updateInfo'))
        return self
