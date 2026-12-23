"""
Request entity for CreateKeyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateKeyRequest(AbstractModel):
    """
    Request entity for CreateKeyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_spec, protected_by, origin, description=None, key_usage=None, rotate_cycle=None):
        """
        Initialize CreateKeyRequest request entity.

        :param key_spec: key_spec parameter
        :type key_spec: str (required)

        :param protected_by: 保护级别：`SOFTWARE` 或 `HSM`。
        :type protected_by: str (required)

        :param origin: 来源：`BAIDU_KMS` 或 `EXTERNAL`。
        :type origin: str (required)

        :param description: 密钥描述。
        :type description: str (optional)

        :param key_usage: 密钥用途，CLI 默认发送 `ENCRYPT_DECRYPT`。
        :type key_usage: str (optional)

        :param rotate_cycle: 轮转周期，7–365 天。
        :type rotate_cycle: int (optional)
        """
        super().__init__()
        self.key_spec = key_spec
        self.protected_by = protected_by
        self.origin = origin
        self.description = description
        self.key_usage = key_usage
        self.rotate_cycle = rotate_cycle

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
        if self.key_spec is not None:
            result['keySpec'] = self.key_spec
        if self.protected_by is not None:
            result['protectedBy'] = self.protected_by
        if self.origin is not None:
            result['origin'] = self.origin
        if self.description is not None:
            result['description'] = self.description
        if self.key_usage is not None:
            result['keyUsage'] = self.key_usage
        if self.rotate_cycle is not None:
            result['rotateCycle'] = self.rotate_cycle
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateKeyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keySpec') is not None:
            self.key_spec = m.get('keySpec')
        if m.get('protectedBy') is not None:
            self.protected_by = m.get('protectedBy')
        if m.get('origin') is not None:
            self.origin = m.get('origin')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('keyUsage') is not None:
            self.key_usage = m.get('keyUsage')
        if m.get('rotateCycle') is not None:
            self.rotate_cycle = m.get('rotateCycle')
        return self
