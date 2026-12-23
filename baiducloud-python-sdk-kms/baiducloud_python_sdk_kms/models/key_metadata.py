"""
KeyMetadata information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class KeyMetadata(AbstractModel):
    """
    KeyMetadata
    """

    def __init__(
        self,
        key_id=None,
        creation_date=None,
        key_state=None,
        description=None,
        region=None,
        origin=None,
        key_spec=None,
        key_usage=None,
        protected_by=None,
        deletion_date=None,
        rotate_cycle=None,
        next_rotate_time=None,
    ):
        """
        Initialize KeyMetadata instance.

        :param key_id: 密钥 ID
        :type key_id: str (optional)

        :param creation_date: 创建时间
        :type creation_date: str (optional)

        :param key_state: 密钥状态
        :type key_state: str (optional)

        :param description: 密钥描述
        :type description: str (optional)

        :param region: 区域
        :type region: str (optional)

        :param origin: 密钥来源
        :type origin: str (optional)

        :param key_spec: 密钥类型
        :type key_spec: str (optional)

        :param key_usage: 密钥用途
        :type key_usage: str (optional)

        :param protected_by: 保护级别
        :type protected_by: str (optional)

        :param deletion_date: 计划删除时间
        :type deletion_date: str (optional)

        :param rotate_cycle: 轮转周期（天）
        :type rotate_cycle: int (optional)

        :param next_rotate_time: 下次轮转时间
        :type next_rotate_time: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.creation_date = creation_date
        self.key_state = key_state
        self.description = description
        self.region = region
        self.origin = origin
        self.key_spec = key_spec
        self.key_usage = key_usage
        self.protected_by = protected_by
        self.deletion_date = deletion_date
        self.rotate_cycle = rotate_cycle
        self.next_rotate_time = next_rotate_time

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
        if self.key_id is not None:
            result['keyId'] = self.key_id
        if self.creation_date is not None:
            result['creationDate'] = self.creation_date
        if self.key_state is not None:
            result['keyState'] = self.key_state
        if self.description is not None:
            result['description'] = self.description
        if self.region is not None:
            result['region'] = self.region
        if self.origin is not None:
            result['origin'] = self.origin
        if self.key_spec is not None:
            result['keySpec'] = self.key_spec
        if self.key_usage is not None:
            result['keyUsage'] = self.key_usage
        if self.protected_by is not None:
            result['protectedBy'] = self.protected_by
        if self.deletion_date is not None:
            result['deletionDate'] = self.deletion_date
        if self.rotate_cycle is not None:
            result['rotateCycle'] = self.rotate_cycle
        if self.next_rotate_time is not None:
            result['nextRotateTime'] = self.next_rotate_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: KeyMetadata

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('creationDate') is not None:
            self.creation_date = m.get('creationDate')
        if m.get('keyState') is not None:
            self.key_state = m.get('keyState')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('origin') is not None:
            self.origin = m.get('origin')
        if m.get('keySpec') is not None:
            self.key_spec = m.get('keySpec')
        if m.get('keyUsage') is not None:
            self.key_usage = m.get('keyUsage')
        if m.get('protectedBy') is not None:
            self.protected_by = m.get('protectedBy')
        if m.get('deletionDate') is not None:
            self.deletion_date = m.get('deletionDate')
        if m.get('rotateCycle') is not None:
            self.rotate_cycle = m.get('rotateCycle')
        if m.get('nextRotateTime') is not None:
            self.next_rotate_time = m.get('nextRotateTime')
        return self
