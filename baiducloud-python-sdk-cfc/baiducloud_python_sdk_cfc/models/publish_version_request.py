"""
Request entity for PublishVersionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PublishVersionRequest(AbstractModel):
    """
    Request entity for PublishVersionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, description=None, code_sha256=None):
        """
        Initialize PublishVersionRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param description: 版本描述，最多 125 个字符。成功时在 VersionDesc 中返回。
        :type description: str (optional)

        :param code_sha256: 代码包的 SHA-256 摘要。传入时须与 $LATEST 当前使用的代码包摘要一致。
        :type code_sha256: str (optional)
        """
        super().__init__()
        self.function_name = function_name
        self.description = description
        self.code_sha256 = code_sha256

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
        if self.description is not None:
            result['Description'] = self.description
        if self.code_sha256 is not None:
            result['CodeSha256'] = self.code_sha256
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PublishVersionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('CodeSha256') is not None:
            self.code_sha256 = m.get('CodeSha256')
        return self
