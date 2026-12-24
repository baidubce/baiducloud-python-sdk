"""
Request entity for CreateAliasRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateAliasRequest(AbstractModel):
    """
    Request entity for CreateAliasRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, name, function_version, description=None, additional_version_weights=None):
        """
        Initialize CreateAliasRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param name: 长度为 1 至 64 个字符，可使用字母、数字、连字符和下划线。
        :type name: str (required)

        :param function_version: 别名指向的主版本号或 $LATEST。指定附加版本时须使用已发布的版本号。
        :type function_version: str (required)

        :param description: 别名描述，最长 125 个字符。
        :type description: str (optional)

        :param additional_version_weights: 键为已发布的附加版本号，值为分配给它的流量比例，范围为 0 至 1。提供时只能包含一个版本，不可传空对象。
        :type additional_version_weights: Dict[str, float] (optional)
        """
        super().__init__()
        self.function_name = function_name
        self.name = name
        self.function_version = function_version
        self.description = description
        self.additional_version_weights = additional_version_weights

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
        if self.name is not None:
            result['Name'] = self.name
        if self.function_version is not None:
            result['FunctionVersion'] = self.function_version
        if self.description is not None:
            result['Description'] = self.description
        if self.additional_version_weights is not None:
            result['AdditionalVersionWeights'] = self.additional_version_weights
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateAliasRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('Name') is not None:
            self.name = m.get('Name')
        if m.get('FunctionVersion') is not None:
            self.function_version = m.get('FunctionVersion')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('AdditionalVersionWeights') is not None:
            self.additional_version_weights = m.get('AdditionalVersionWeights')
        return self
