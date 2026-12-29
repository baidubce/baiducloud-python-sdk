"""
ConfigureKMSEncryption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ConfigureKMSEncryption(AbstractModel):
    """
    ConfigureKMSEncryption
    """

    def __init__(self, action=None, kms_key_id=None):
        """
        Initialize ConfigureKMSEncryption instance.

        :param action: 操作类型，可选值：`enable`（开启）、`disable`（关闭）
        :type action: str (optional)

        :param kms_key_id: KMS 密钥 ID。当 action 为 `enable` 时必填
        :type kms_key_id: str (optional)
        """
        super().__init__()
        self.action = action
        self.kms_key_id = kms_key_id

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
        if self.action is not None:
            result['action'] = self.action
        if self.kms_key_id is not None:
            result['kmsKeyID'] = self.kms_key_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ConfigureKMSEncryption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('kmsKeyID') is not None:
            self.kms_key_id = m.get('kmsKeyID')
        return self
