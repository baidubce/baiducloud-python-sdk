"""
Request entity for InstanceUpgradeMiniVersionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InstanceUpgradeMiniVersionRequest(AbstractModel):
    """
    Request entity for InstanceUpgradeMiniVersionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, target_minor_version, effective_time):
        """
        Initialize InstanceUpgradeMiniVersionRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param target_minor_version: 要升级的目标小版本。此值可通过查询当前实例支持升级的小版本列表拿到
        :type target_minor_version: str (required)

        :param effective_time: effective_time parameter
        :type effective_time: str (required)
        """
        super().__init__()
        self.instance_id = instance_id
        self.target_minor_version = target_minor_version
        self.effective_time = effective_time

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.target_minor_version is not None:
            result['targetMinorVersion'] = self.target_minor_version
        if self.effective_time is not None:
            result['effectiveTime'] = self.effective_time
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstanceUpgradeMiniVersionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('targetMinorVersion') is not None:
            self.target_minor_version = m.get('targetMinorVersion')
        if m.get('effectiveTime') is not None:
            self.effective_time = m.get('effectiveTime')
        return self
