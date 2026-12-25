"""
EncryptedRsaKey information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EncryptedRsaKey(AbstractModel):
    """
    EncryptedRsaKey
    """

    def __init__(
        self,
        public_key_der=None,
        encrypted_d=None,
        encrypted_p=None,
        encrypted_q=None,
        encrypted_dp=None,
        encrypted_dq=None,
        encrypted_qinv=None,
    ):
        """
        Initialize EncryptedRsaKey instance.

        :param public_key_der: 公钥 DER 编码，Base64
        :type public_key_der: str (optional)

        :param encrypted_d: D 分量经信封密钥 AES-128-ECB 加密后 Base64
        :type encrypted_d: str (optional)

        :param encrypted_p: P 分量，加密方式同上
        :type encrypted_p: str (optional)

        :param encrypted_q: Q 分量，加密方式同上
        :type encrypted_q: str (optional)

        :param encrypted_dp: Dp 分量，加密方式同上
        :type encrypted_dp: str (optional)

        :param encrypted_dq: Dq 分量，加密方式同上
        :type encrypted_dq: str (optional)

        :param encrypted_qinv: Qinv 分量，加密方式同上
        :type encrypted_qinv: str (optional)
        """
        super().__init__()
        self.public_key_der = public_key_der
        self.encrypted_d = encrypted_d
        self.encrypted_p = encrypted_p
        self.encrypted_q = encrypted_q
        self.encrypted_dp = encrypted_dp
        self.encrypted_dq = encrypted_dq
        self.encrypted_qinv = encrypted_qinv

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
        if self.encrypted_d is not None:
            result['encryptedD'] = self.encrypted_d
        if self.encrypted_p is not None:
            result['encryptedP'] = self.encrypted_p
        if self.encrypted_q is not None:
            result['encryptedQ'] = self.encrypted_q
        if self.encrypted_dp is not None:
            result['encryptedDp'] = self.encrypted_dp
        if self.encrypted_dq is not None:
            result['encryptedDq'] = self.encrypted_dq
        if self.encrypted_qinv is not None:
            result['encryptedQinv'] = self.encrypted_qinv
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EncryptedRsaKey

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('publicKeyDer') is not None:
            self.public_key_der = m.get('publicKeyDer')
        if m.get('encryptedD') is not None:
            self.encrypted_d = m.get('encryptedD')
        if m.get('encryptedP') is not None:
            self.encrypted_p = m.get('encryptedP')
        if m.get('encryptedQ') is not None:
            self.encrypted_q = m.get('encryptedQ')
        if m.get('encryptedDp') is not None:
            self.encrypted_dp = m.get('encryptedDp')
        if m.get('encryptedDq') is not None:
            self.encrypted_dq = m.get('encryptedDq')
        if m.get('encryptedQinv') is not None:
            self.encrypted_qinv = m.get('encryptedQinv')
        return self
