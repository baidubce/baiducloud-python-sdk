"""
Request entity for ImportAsymmetricKeyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_kms.models.encrypted_rsa_key import EncryptedRsaKey
from baiducloud_python_sdk_kms.models.encrypted_sm2_key import EncryptedSm2Key


class ImportAsymmetricKeyRequest(AbstractModel):
    """
    Request entity for ImportAsymmetricKeyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        key_id,
        import_token,
        encrypted_key_encryption_key,
        asymmetric_key_spec=None,
        asymmetric_key_usage=None,
        encrypted_rsa_key=None,
        encrypted_sm2_key=None,
    ):
        """
        Initialize ImportAsymmetricKeyRequest request entity.

        :param key_id: CMK ID。
        :type key_id: str (required)

        :param import_token: 导入令牌。
        :type import_token: str (required)

        :param encrypted_key_encryption_key: 包装密钥加密后的信封密钥密文，Base64 编码。
        :type encrypted_key_encryption_key: str (required)

        :param asymmetric_key_spec: 非对称密钥规格；官网列出 `RSA_1024`、`RSA_2048`、`RSA_4096`、`SM2_256`。
        :type asymmetric_key_spec: str (optional)

        :param asymmetric_key_usage: 密钥用途；官网示例为 `ENCRYPT_DECRYPT`。
        :type asymmetric_key_usage: str (optional)

        :param encrypted_rsa_key: encrypted_rsa_key parameter
        :type encrypted_rsa_key: EncryptedRsaKey (optional)

        :param encrypted_sm2_key: encrypted_sm2_key parameter
        :type encrypted_sm2_key: EncryptedSm2Key (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.import_token = import_token
        self.encrypted_key_encryption_key = encrypted_key_encryption_key
        self.asymmetric_key_spec = asymmetric_key_spec
        self.asymmetric_key_usage = asymmetric_key_usage
        self.encrypted_rsa_key = encrypted_rsa_key
        self.encrypted_sm2_key = encrypted_sm2_key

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
        if self.encrypted_key_encryption_key is not None:
            result['encryptedKeyEncryptionKey'] = self.encrypted_key_encryption_key
        if self.asymmetric_key_spec is not None:
            result['asymmetricKeySpec'] = self.asymmetric_key_spec
        if self.asymmetric_key_usage is not None:
            result['asymmetricKeyUsage'] = self.asymmetric_key_usage
        if self.encrypted_rsa_key is not None:
            result['encryptedRsaKey'] = self.encrypted_rsa_key.to_dict()
        if self.encrypted_sm2_key is not None:
            result['encryptedSm2Key'] = self.encrypted_sm2_key.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ImportAsymmetricKeyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('importToken') is not None:
            self.import_token = m.get('importToken')
        if m.get('encryptedKeyEncryptionKey') is not None:
            self.encrypted_key_encryption_key = m.get('encryptedKeyEncryptionKey')
        if m.get('asymmetricKeySpec') is not None:
            self.asymmetric_key_spec = m.get('asymmetricKeySpec')
        if m.get('asymmetricKeyUsage') is not None:
            self.asymmetric_key_usage = m.get('asymmetricKeyUsage')
        if m.get('encryptedRsaKey') is not None:
            self.encrypted_rsa_key = EncryptedRsaKey().from_dict(m.get('encryptedRsaKey'))
        if m.get('encryptedSm2Key') is not None:
            self.encrypted_sm2_key = EncryptedSm2Key().from_dict(m.get('encryptedSm2Key'))
        return self
