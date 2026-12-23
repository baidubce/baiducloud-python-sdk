"""
Response model for CalculateDigestResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CalculateDigestResponse(BceResponse):
    """
    CalculateDigestResponse
    """

    def __init__(self, key_id=None, hash_context_in=None, digest=None):
        """
        Initialize CalculateDigestResponse response.

        :param key_id: CMK ID。
        :type key_id: str (optional)

        :param hash_context_in: 后续数据包所需的 Base64 上下文；非最后一个数据包时有值，否则为空字符串。
        :type hash_context_in: str (optional)

        :param digest: 最后一个数据包产生的摘要（Base64 编码）；非最后一个数据包时为空。
        :type digest: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.hash_context_in = hash_context_in
        self.digest = digest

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
        if self.hash_context_in is not None:
            result['hashContextIn'] = self.hash_context_in
        if self.digest is not None:
            result['digest'] = self.digest
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CalculateDigestResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('hashContextIn') is not None:
            self.hash_context_in = m.get('hashContextIn')
        if m.get('digest') is not None:
            self.digest = m.get('digest')
        return self
