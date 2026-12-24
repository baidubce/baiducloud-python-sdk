"""
Request entity for ImportAsymmetricKeyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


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
        encrypted_rsa_key_public_key_der,
        encrypted_rsa_key_encrypted_d,
        encrypted_rsa_key_encrypted_p,
        encrypted_rsa_key_encrypted_q,
        encrypted_rsa_key_encrypted_dp,
        encrypted_rsa_key_encrypted_dq,
        encrypted_rsa_key_encrypted_qinv,
        encrypted_sm2_key,
        encrypted_sm2_key_public_key_der,
        encrypted_sm2_key_encrypted_private_key,
        asymmetric_key_spec=None,
        asymmetric_key_usage=None,
        encrypted_rsa_key=None,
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

        :param encrypted_rsa_key: RSA 密钥材料对象。
        :type encrypted_rsa_key: object (optional)

        :param encrypted_rsa_key_public_key_der: 公钥 DER 编码，Base64 编码。
        :type encrypted_rsa_key_public_key_der: str (required)

        :param encrypted_rsa_key_encrypted_d: RSA 私钥 D 分量的信封密钥加密结果，Base64 编码。
        :type encrypted_rsa_key_encrypted_d: str (required)

        :param encrypted_rsa_key_encrypted_p: RSA 私钥 P 分量的信封密钥加密结果，Base64 编码。
        :type encrypted_rsa_key_encrypted_p: str (required)

        :param encrypted_rsa_key_encrypted_q: RSA 私钥 Q 分量的信封密钥加密结果，Base64 编码。
        :type encrypted_rsa_key_encrypted_q: str (required)

        :param encrypted_rsa_key_encrypted_dp: RSA 私钥 Dp 分量的信封密钥加密结果，Base64 编码。
        :type encrypted_rsa_key_encrypted_dp: str (required)

        :param encrypted_rsa_key_encrypted_dq: RSA 私钥 Dq 分量的信封密钥加密结果，Base64 编码。
        :type encrypted_rsa_key_encrypted_dq: str (required)

        :param encrypted_rsa_key_encrypted_qinv: RSA 私钥 Qinv 分量的信封密钥加密结果，Base64 编码。
        :type encrypted_rsa_key_encrypted_qinv: str (required)

        :param encrypted_sm2_key: SM2 密钥材料对象。
        :type encrypted_sm2_key: object (required)

        :param encrypted_sm2_key_public_key_der: 公钥 DER 编码，Base64 编码。
        :type encrypted_sm2_key_public_key_der: str (required)

        :param encrypted_sm2_key_encrypted_private_key: 私钥的信封密钥加密结果，Base64 编码。
        :type encrypted_sm2_key_encrypted_private_key: str (required)
        """
        super().__init__()
        self.key_id = key_id
        self.import_token = import_token
        self.encrypted_key_encryption_key = encrypted_key_encryption_key
        self.asymmetric_key_spec = asymmetric_key_spec
        self.asymmetric_key_usage = asymmetric_key_usage
        self.encrypted_rsa_key = encrypted_rsa_key
        self.encrypted_rsa_key_public_key_der = encrypted_rsa_key_public_key_der
        self.encrypted_rsa_key_encrypted_d = encrypted_rsa_key_encrypted_d
        self.encrypted_rsa_key_encrypted_p = encrypted_rsa_key_encrypted_p
        self.encrypted_rsa_key_encrypted_q = encrypted_rsa_key_encrypted_q
        self.encrypted_rsa_key_encrypted_dp = encrypted_rsa_key_encrypted_dp
        self.encrypted_rsa_key_encrypted_dq = encrypted_rsa_key_encrypted_dq
        self.encrypted_rsa_key_encrypted_qinv = encrypted_rsa_key_encrypted_qinv
        self.encrypted_sm2_key = encrypted_sm2_key
        self.encrypted_sm2_key_public_key_der = encrypted_sm2_key_public_key_der
        self.encrypted_sm2_key_encrypted_private_key = encrypted_sm2_key_encrypted_private_key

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
            result['encryptedRsaKey'] = self.encrypted_rsa_key
        if self.encrypted_rsa_key_public_key_der is not None:
            result['encryptedRsaKey.publicKeyDer'] = self.encrypted_rsa_key_public_key_der
        if self.encrypted_rsa_key_encrypted_d is not None:
            result['encryptedRsaKey.encryptedD'] = self.encrypted_rsa_key_encrypted_d
        if self.encrypted_rsa_key_encrypted_p is not None:
            result['encryptedRsaKey.encryptedP'] = self.encrypted_rsa_key_encrypted_p
        if self.encrypted_rsa_key_encrypted_q is not None:
            result['encryptedRsaKey.encryptedQ'] = self.encrypted_rsa_key_encrypted_q
        if self.encrypted_rsa_key_encrypted_dp is not None:
            result['encryptedRsaKey.encryptedDp'] = self.encrypted_rsa_key_encrypted_dp
        if self.encrypted_rsa_key_encrypted_dq is not None:
            result['encryptedRsaKey.encryptedDq'] = self.encrypted_rsa_key_encrypted_dq
        if self.encrypted_rsa_key_encrypted_qinv is not None:
            result['encryptedRsaKey.encryptedQinv'] = self.encrypted_rsa_key_encrypted_qinv
        if self.encrypted_sm2_key is not None:
            result['encryptedSm2Key'] = self.encrypted_sm2_key
        if self.encrypted_sm2_key_public_key_der is not None:
            result['encryptedSm2Key.publicKeyDer'] = self.encrypted_sm2_key_public_key_der
        if self.encrypted_sm2_key_encrypted_private_key is not None:
            result['encryptedSm2Key.encryptedPrivateKey'] = self.encrypted_sm2_key_encrypted_private_key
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
            self.encrypted_rsa_key = m.get('encryptedRsaKey')
        if m.get('encryptedRsaKey.publicKeyDer') is not None:
            self.encrypted_rsa_key_public_key_der = m.get('encryptedRsaKey.publicKeyDer')
        if m.get('encryptedRsaKey.encryptedD') is not None:
            self.encrypted_rsa_key_encrypted_d = m.get('encryptedRsaKey.encryptedD')
        if m.get('encryptedRsaKey.encryptedP') is not None:
            self.encrypted_rsa_key_encrypted_p = m.get('encryptedRsaKey.encryptedP')
        if m.get('encryptedRsaKey.encryptedQ') is not None:
            self.encrypted_rsa_key_encrypted_q = m.get('encryptedRsaKey.encryptedQ')
        if m.get('encryptedRsaKey.encryptedDp') is not None:
            self.encrypted_rsa_key_encrypted_dp = m.get('encryptedRsaKey.encryptedDp')
        if m.get('encryptedRsaKey.encryptedDq') is not None:
            self.encrypted_rsa_key_encrypted_dq = m.get('encryptedRsaKey.encryptedDq')
        if m.get('encryptedRsaKey.encryptedQinv') is not None:
            self.encrypted_rsa_key_encrypted_qinv = m.get('encryptedRsaKey.encryptedQinv')
        if m.get('encryptedSm2Key') is not None:
            self.encrypted_sm2_key = m.get('encryptedSm2Key')
        if m.get('encryptedSm2Key.publicKeyDer') is not None:
            self.encrypted_sm2_key_public_key_der = m.get('encryptedSm2Key.publicKeyDer')
        if m.get('encryptedSm2Key.encryptedPrivateKey') is not None:
            self.encrypted_sm2_key_encrypted_private_key = m.get('encryptedSm2Key.encryptedPrivateKey')
        return self
