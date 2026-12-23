"""
Request entity for ImportKeyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ImportKeyRequest(AbstractModel):
    """
    Request entity for ImportKeyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_id, import_token, encrypted_key, key_spec=None, key_usage=None):
        """
        Initialize ImportKeyRequest request entity.

        :param key_id: CMK ID。
        :type key_id: str (required)

        :param import_token: `GetParametersForImport` 返回的导入令牌。
        :type import_token: str (required)

        :param encrypted_key: 使用包装公钥加密后的密钥材料，Base64 编码。
        :type encrypted_key: str (required)

        :param key_spec: 密钥规格；官网列出 `AES_128`、`AES_256`、`SM1`、`SM4`。
        :type key_spec: str (optional)

        :param key_usage: 密钥用途；官网列出 `ENCRYPT_DECRYPT`。
        :type key_usage: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.import_token = import_token
        self.encrypted_key = encrypted_key
        self.key_spec = key_spec
        self.key_usage = key_usage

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
        if self.import_token is not None:
            result['importToken'] = self.import_token
        if self.encrypted_key is not None:
            result['encryptedKey'] = self.encrypted_key
        if self.key_spec is not None:
            result['keySpec'] = self.key_spec
        if self.key_usage is not None:
            result['keyUsage'] = self.key_usage
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ImportKeyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('importToken') is not None:
            self.import_token = m.get('importToken')
        if m.get('encryptedKey') is not None:
            self.encrypted_key = m.get('encryptedKey')
        if m.get('keySpec') is not None:
            self.key_spec = m.get('keySpec')
        if m.get('keyUsage') is not None:
            self.key_usage = m.get('keyUsage')
        return self
