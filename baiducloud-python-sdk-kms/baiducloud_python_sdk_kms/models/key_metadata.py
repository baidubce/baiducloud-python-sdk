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
        return self
