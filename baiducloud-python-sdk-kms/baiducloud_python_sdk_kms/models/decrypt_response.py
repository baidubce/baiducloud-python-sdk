"""
Response model for DecryptResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DecryptResponse(BceResponse):
    """
    DecryptResponse
    """

    def __init__(self, key_id=None, plaintext=None):
        """
        Initialize DecryptResponse response.

        :param key_id: CMK ID。
        :type key_id: str (optional)

        :param plaintext: 解密后的明文。
        :type plaintext: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.plaintext = plaintext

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
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DecryptResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('plaintext') is not None:
            self.plaintext = m.get('plaintext')
        return self
