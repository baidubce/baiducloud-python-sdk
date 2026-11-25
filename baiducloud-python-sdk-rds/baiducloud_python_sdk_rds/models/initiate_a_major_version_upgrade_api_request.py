"""
Request entity for InitiateAMajorVersionUpgradeApiRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InitiateAMajorVersionUpgradeApiRequest(AbstractModel):
    """
    Request entity for InitiateAMajorVersionUpgradeApiRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, target_major_version, effective_time):
        """
        Initialize InitiateAMajorVersionUpgradeApiRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param target_major_version: 目标大版本
        :type target_major_version: str (required)

        :param effective_time: 任务类型， immediate - 立即升级 timewindow - 时间窗口
        :type effective_time: str (required)
        """
        super().__init__()
        self.instance_id = instance_id
        self.target_major_version = target_major_version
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
        if self.target_major_version is not None:
            result['targetMajorVersion'] = self.target_major_version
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
        :rtype: InitiateAMajorVersionUpgradeApiRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('targetMajorVersion') is not None:
            self.target_major_version = m.get('targetMajorVersion')
        if m.get('effectiveTime') is not None:
            self.effective_time = m.get('effectiveTime')
        return self
