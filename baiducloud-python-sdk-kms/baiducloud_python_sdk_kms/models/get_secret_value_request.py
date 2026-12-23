"""
Request entity for GetSecretValueRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GetSecretValueRequest(AbstractModel):
    """
    Request entity for GetSecretValueRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, secret_id, secret_version=None, secret_stage=None):
        """
        Initialize GetSecretValueRequest request entity.

        :param secret_id: 凭据 ID。
        :type secret_id: str (required)

        :param secret_version: 凭据版本；未指定版本时官网说明默认取最新版本。
        :type secret_version: str (optional)

        :param secret_stage: 通用凭据的版本阶段；官网列出 `current`、`previous`。
        :type secret_stage: str (optional)
        """
        super().__init__()
        self.secret_id = secret_id
        self.secret_version = secret_version
        self.secret_stage = secret_stage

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
        if self.secret_stage is not None:
            result['SecretStage'] = self.secret_stage
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetSecretValueRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('SecretId') is not None:
            self.secret_id = m.get('SecretId')
        if m.get('SecretVersion') is not None:
            self.secret_version = m.get('SecretVersion')
        if m.get('SecretStage') is not None:
            self.secret_stage = m.get('SecretStage')
        return self
