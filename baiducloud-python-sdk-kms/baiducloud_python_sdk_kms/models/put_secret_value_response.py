"""
Response model for PutSecretValueResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class PutSecretValueResponse(BceResponse):
    """
    PutSecretValueResponse
    """

    def __init__(self, secret_id=None, success=None):
        """
        Initialize PutSecretValueResponse response.

        :param secret_id: 凭据 ID。
        :type secret_id: str (optional)

        :param success: 操作是否成功。
        :type success: bool (optional)
        """
        super().__init__()
        self.secret_id = secret_id
        self.success = success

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
        if self.secret_id is not None:
            result['SecretId'] = self.secret_id
        if self.success is not None:
            result['Success'] = self.success
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PutSecretValueResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('SecretId') is not None:
            self.secret_id = m.get('SecretId')
        if m.get('Success') is not None:
            self.success = m.get('Success')
        return self
