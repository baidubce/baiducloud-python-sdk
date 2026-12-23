"""
Response model for EncryptResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class EncryptResponse(BceResponse):
    """
    EncryptResponse
    """

    def __init__(self, key_id=None, ciphertext=None):
        """
        Initialize EncryptResponse response.

        :param key_id: CMK ID。
        :type key_id: str (optional)

        :param ciphertext: 密文。
        :type ciphertext: str (optional)
        """
        super().__init__()
        self.key_id = key_id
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
        :rtype: EncryptResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('ciphertext') is not None:
            self.ciphertext = m.get('ciphertext')
        return self
