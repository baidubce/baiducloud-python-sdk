"""
Request entity for GetSecretInfoRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GetSecretInfoRequest(AbstractModel):
    """
    Request entity for GetSecretInfoRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, secret_id):
        """
        Initialize GetSecretInfoRequest request entity.

        :param secret_id: 凭据 ID。
        :type secret_id: str (required)
        """
        super().__init__()
        self.secret_id = secret_id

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
        if self.secret_id is not None:
            result['SecretId'] = self.secret_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetSecretInfoRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('SecretId') is not None:
            self.secret_id = m.get('SecretId')
        return self
