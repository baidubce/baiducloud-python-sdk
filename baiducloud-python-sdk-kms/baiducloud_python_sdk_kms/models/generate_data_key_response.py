"""
Response model for GenerateDataKeyResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GenerateDataKeyResponse(BceResponse):
    """
    GenerateDataKeyResponse
    """

    def __init__(self, key_id=None, plaintext=None, ciphertext=None):
        """
        Initialize GenerateDataKeyResponse response.

        :param key_id: CMK ID。
        :type key_id: str (optional)

        :param plaintext: 数据密钥明文，Base64 编码。
        :type plaintext: str (optional)

        :param ciphertext: 数据密钥密文，Base64 编码。官网参数表将此字段标成 Integer，但示例和语义均为 Base64 密文字符串。
        :type ciphertext: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.plaintext = plaintext
        self.ciphertext = ciphertext

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.key_id is not None:
            result['keyId'] = self.key_id
        if self.plaintext is not None:
            result['plaintext'] = self.plaintext
        if self.ciphertext is not None:
            result['ciphertext'] = self.ciphertext
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GenerateDataKeyResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('plaintext') is not None:
            self.plaintext = m.get('plaintext')
        if m.get('ciphertext') is not None:
            self.ciphertext = m.get('ciphertext')
        return self
