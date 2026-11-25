"""
GroupMember information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GroupMember(AbstractModel):
    """
    GroupMember
    """

    def __init__(
        self, instance_id=None, instance_id_short=None, region=None, azone=None, status=None, lock_mode=None, name=None
    ):
        """
        Initialize GroupMember instance.

        :param instance_id: 实例Id
        :type instance_id: str (optional)

        :param instance_id_short: 短实例Id
        :type instance_id_short: str (optional)

        :param region: 地域
        :type region: str (optional)

        :param azone: 可用区
        :type azone: str (optional)

        :param status: 实例状态
        :type status: str (optional)

        :param lock_mode: 锁定模式
        :type lock_mode: str (optional)

        :param name: 实例名称
        :type name: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.instance_id_short = instance_id_short
        self.region = region
        self.azone = azone
        self.status = status
        self.lock_mode = lock_mode
        self.name = name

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
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.instance_id_short is not None:
            result['instanceIdShort'] = self.instance_id_short
        if self.region is not None:
            result['region'] = self.region
        if self.azone is not None:
            result['azone'] = self.azone
        if self.status is not None:
            result['status'] = self.status
        if self.lock_mode is not None:
            result['lockMode'] = self.lock_mode
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GroupMember

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('instanceIdShort') is not None:
            self.instance_id_short = m.get('instanceIdShort')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('azone') is not None:
            self.azone = m.get('azone')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('lockMode') is not None:
            self.lock_mode = m.get('lockMode')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self
