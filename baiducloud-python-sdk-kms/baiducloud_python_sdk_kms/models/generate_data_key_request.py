"""
Request entity for GenerateDataKeyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GenerateDataKeyRequest(AbstractModel):
    """
    Request entity for GenerateDataKeyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_id, key_spec=None, number_of_bytes=None):
        """
        Initialize GenerateDataKeyRequest request entity.

        :param key_id: CMK ID。
        :type key_id: str (required)

        :param key_spec: 数据密钥规格；官网列出 `AES_128`、`AES_256`。
        :type key_spec: str (optional)

        :param number_of_bytes: 数据密钥字节数；与 `keySpec` 同时指定时以此字段为准。
        :type number_of_bytes: int (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.key_spec = key_spec
        self.number_of_bytes = number_of_bytes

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
        if self.key_id is not None:
            result['keyId'] = self.key_id
        if self.key_spec is not None:
            result['keySpec'] = self.key_spec
        if self.number_of_bytes is not None:
            result['numberOfBytes'] = self.number_of_bytes
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GenerateDataKeyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('keySpec') is not None:
            self.key_spec = m.get('keySpec')
        if m.get('numberOfBytes') is not None:
            self.number_of_bytes = m.get('numberOfBytes')
        return self
