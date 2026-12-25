"""
Request entity for VerifyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class VerifyRequest(AbstractModel):
    """
    Request entity for VerifyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_id, algorithm, signature, message, key_version, message_type=None):
        """
        Initialize VerifyRequest request entity.

        :param key_id: 非对称 CMK ID。
        :type key_id: str (required)

        :param algorithm: 验签算法；官网列出 `RSA_PKCS1_SHA_256`、`SM2DSA` 等。
        :type algorithm: str (required)

        :param signature: Base64 编码签名值。
        :type signature: str (required)

        :param message: Base64 编码的消息原文或摘要；长度规则同 `Sign`。
        :type message: str (required)

        :param key_version: 密钥版本，取 Sign 返回的 `keyVersion`。
        :type key_version: str (required)

        :param message_type: `RAW` 或 `DIGEST`；不传默认为 `RAW`。
        :type message_type: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.algorithm = algorithm
        self.signature = signature
        self.message = message
        self.key_version = key_version
        self.message_type = message_type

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
        if self.algorithm is not None:
            result['algorithm'] = self.algorithm
        if self.signature is not None:
            result['signature'] = self.signature
        if self.message is not None:
            result['message'] = self.message
        if self.key_version is not None:
            result['keyVersion'] = self.key_version
        if self.message_type is not None:
            result['messageType'] = self.message_type
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: VerifyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('algorithm') is not None:
            self.algorithm = m.get('algorithm')
        if m.get('signature') is not None:
            self.signature = m.get('signature')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('keyVersion') is not None:
            self.key_version = m.get('keyVersion')
        if m.get('messageType') is not None:
            self.message_type = m.get('messageType')
        return self
