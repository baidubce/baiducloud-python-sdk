"""
EncryptedSm2Key information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EncryptedSm2Key(AbstractModel):
    """
    EncryptedSm2Key
    """

    def __init__(self, public_key_der=None, encrypted_private_key=None):
        """
        Initialize EncryptedSm2Key instance.

        :param public_key_der: 公钥 DER 编码，Base64
        :type public_key_der: str (optional)

        :param encrypted_private_key: 私钥经信封密钥 AES-128-ECB 加密后 Base64
        :type encrypted_private_key: str (optional)
        """
        super().__init__()
        self.public_key_der = public_key_der
        self.encrypted_private_key = encrypted_private_key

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
        if self.public_key_der is not None:
            result['publicKeyDer'] = self.public_key_der
        if self.encrypted_private_key is not None:
            result['encryptedPrivateKey'] = self.encrypted_private_key
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EncryptedSm2Key

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('publicKeyDer') is not None:
            self.public_key_der = m.get('publicKeyDer')
        if m.get('encryptedPrivateKey') is not None:
            self.encrypted_private_key = m.get('encryptedPrivateKey')
        return self
