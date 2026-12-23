"""
Response model for GetParametersForImportResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GetParametersForImportResponse(BceResponse):
    """
    GetParametersForImportResponse
    """

    def __init__(self, key_id=None, import_token=None, token_valid_till=None, public_key=None):
        """
        Initialize GetParametersForImportResponse response.

        :param key_id: CMK ID。
        :type key_id: str (optional)

        :param import_token: 导入令牌。
        :type import_token: str (optional)

        :param token_valid_till: 令牌有效截止时间（UTC）。
        :type token_valid_till: str (optional)

        :param public_key: 按 `publicKeyEncoding` 编码的包装公钥。
        :type public_key: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.import_token = import_token
        self.token_valid_till = token_valid_till
        self.public_key = public_key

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
        if self.import_token is not None:
            result['importToken'] = self.import_token
        if self.token_valid_till is not None:
            result['tokenValidTill'] = self.token_valid_till
        if self.public_key is not None:
            result['publicKey'] = self.public_key
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetParametersForImportResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('importToken') is not None:
            self.import_token = m.get('importToken')
        if m.get('tokenValidTill') is not None:
            self.token_valid_till = m.get('tokenValidTill')
        if m.get('publicKey') is not None:
            self.public_key = m.get('publicKey')
        return self
