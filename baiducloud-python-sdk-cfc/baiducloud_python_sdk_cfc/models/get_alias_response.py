"""
Response model for GetAliasResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GetAliasResponse(BceResponse):
    """
    GetAliasResponse
    """

    def __init__(
        self,
        id=None,
        alias_brn=None,
        alias_arn=None,
        function_name=None,
        function_version=None,
        name=None,
        description=None,
        uid=None,
        updated_at=None,
        created_at=None,
        additional_version_weights=None,
    ):
        """
        Initialize GetAliasResponse response.

        :param id: 别名的数值标识。
        :type id: int (optional)

        :param alias_brn: 别名的百度云资源标识。
        :type alias_brn: str (optional)

        :param alias_arn: 与 AliasBrn 相同。
        :type alias_arn: str (optional)

        :param function_name: 函数名称。
        :type function_name: str (optional)

        :param function_version: 别名指向的主版本。
        :type function_version: str (optional)

        :param name: 别名。
        :type name: str (optional)

        :param description: 别名描述。
        :type description: str (optional)

        :param uid: 函数所属用户的标识。
        :type uid: str (optional)

        :param updated_at: 最后修改时间，采用 RFC 3339 格式。
        :type updated_at: str (optional)

        :param created_at: 创建时间，采用 RFC 3339 格式。
        :type created_at: str (optional)

        :param additional_version_weights: 附加版本号到流量权重的映射。未配置时可能为空对象或 null。
        :type additional_version_weights: Dict[str, float] (optional)
        """
        super().__init__()
        self.id = id
        self.alias_brn = alias_brn
        self.alias_arn = alias_arn
        self.function_name = function_name
        self.function_version = function_version
        self.name = name
        self.description = description
        self.uid = uid
        self.updated_at = updated_at
        self.created_at = created_at
        self.additional_version_weights = additional_version_weights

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
        if self.id is not None:
            result['Id'] = self.id
        if self.alias_brn is not None:
            result['AliasBrn'] = self.alias_brn
        if self.alias_arn is not None:
            result['AliasArn'] = self.alias_arn
        if self.function_name is not None:
            result['FunctionName'] = self.function_name
        if self.function_version is not None:
            result['FunctionVersion'] = self.function_version
        if self.name is not None:
            result['Name'] = self.name
        if self.description is not None:
            result['Description'] = self.description
        if self.uid is not None:
            result['Uid'] = self.uid
        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at
        if self.created_at is not None:
            result['CreatedAt'] = self.created_at
        if self.additional_version_weights is not None:
            result['AdditionalVersionWeights'] = self.additional_version_weights
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetAliasResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')
        if m.get('AliasBrn') is not None:
            self.alias_brn = m.get('AliasBrn')
        if m.get('AliasArn') is not None:
            self.alias_arn = m.get('AliasArn')
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('FunctionVersion') is not None:
            self.function_version = m.get('FunctionVersion')
        if m.get('Name') is not None:
            self.name = m.get('Name')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('Uid') is not None:
            self.uid = m.get('Uid')
        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')
        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')
        if m.get('AdditionalVersionWeights') is not None:
            self.additional_version_weights = m.get('AdditionalVersionWeights')
        return self
