"""
Response model for VerifyResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class VerifyResponse(BceResponse):
    """
    VerifyResponse
    """

    def __init__(self, key_id=None, key_version=None, signature_valid=None):
        """
        Initialize VerifyResponse response.

        :param key_id: CMK ID。
        :type key_id: str (optional)

        :param key_version: 实际使用的密钥版本。
        :type key_version: str (optional)

        :param signature_valid: 签名是否有效。
        :type signature_valid: bool (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.key_version = key_version
        self.signature_valid = signature_valid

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
        if self.key_version is not None:
            result['keyVersion'] = self.key_version
        if self.signature_valid is not None:
            result['signatureValid'] = self.signature_valid
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: VerifyResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('keyVersion') is not None:
            self.key_version = m.get('keyVersion')
        if m.get('signatureValid') is not None:
            self.signature_valid = m.get('signatureValid')
        return self
