"""
Request entity for PutSecretValueRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PutSecretValueRequest(AbstractModel):
    """
    Request entity for PutSecretValueRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, secret_id, secret_version, secret_data):
        """
        Initialize PutSecretValueRequest request entity.

        :param secret_id: 通用凭据 ID。
        :type secret_id: str (required)

        :param secret_version: 新版本，不可与该凭据的已有版本重复。
        :type secret_version: str (required)

        :param secret_data: 新的通用凭据值。
        :type secret_data: str (required)
        """
        super().__init__()
        self.secret_id = secret_id
        self.secret_version = secret_version
        self.secret_data = secret_data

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
        if self.secret_version is not None:
            result['SecretVersion'] = self.secret_version
        if self.secret_data is not None:
            result['SecretData'] = self.secret_data
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PutSecretValueRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('SecretId') is not None:
            self.secret_id = m.get('SecretId')
        if m.get('SecretVersion') is not None:
            self.secret_version = m.get('SecretVersion')
        if m.get('SecretData') is not None:
            self.secret_data = m.get('SecretData')
        return self
