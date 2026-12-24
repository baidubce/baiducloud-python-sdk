"""
Request entity for UpdateAliasRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateAliasRequest(AbstractModel):
    """
    Request entity for UpdateAliasRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, alias_name, function_version, description=None, additional_version_weights=None):
        """
        Initialize UpdateAliasRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param alias_name: alias_name parameter
        :type alias_name: str (required)

        :param function_version: 别名指向的主版本号或 $LATEST。指定附加版本时须使用已发布的版本号。
        :type function_version: str (required)

        :param description: 别名描述，最长 125 个字符。
        :type description: str (optional)

        :param additional_version_weights: additional_version_weights parameter
        :type additional_version_weights: Dict[str, float] (optional)
        """
        super().__init__()
        self.function_name = function_name
        self.alias_name = alias_name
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
        :rtype: UpdateAliasRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('AliasName') is not None:
            self.alias_name = m.get('AliasName')
        if m.get('FunctionVersion') is not None:
            self.function_version = m.get('FunctionVersion')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('AdditionalVersionWeights') is not None:
            self.additional_version_weights = m.get('AdditionalVersionWeights')
        return self
