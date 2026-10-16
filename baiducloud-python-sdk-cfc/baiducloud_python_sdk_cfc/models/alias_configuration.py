# -*- coding: utf-8 -*-
"""
AliasConfiguration information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AliasConfiguration(AbstractModel):
    """
    AliasConfiguration
    """

    def __init__(
        self,
        alias_brn=None,
        alias_arn=None,
        function_name=None,
        function_version=None,
        name=None,
        description=None,
        uid=None,
        updated_at=None,
        created_at=None,
    ):
        """
        Initialize AliasConfiguration instance.

        :param alias_brn: 别名的唯一性资源标志符。
        :type alias_brn: str (optional)

        :param alias_arn: 同AliasBrn，兼容AWS Lambda。
        :type alias_arn: str (optional)

        :param function_name: 函数的名称，由数字、字母、-或\\_组成。长度限制为64个字符。
        :type function_name: str (optional)

        :param function_version: 函数版本。$LATEST表示最新，否则由数字组成。1-32字符。
        :type function_version: str (optional)

        :param name: 别名名称。1-128字符。
        :type name: str (optional)

        :param description: 一个简短的说明，0-256字符。
        :type description: str (optional)

        :param uid: 用户ID（由数字、字母、下划线组成），长度限制128字符。
        :type uid: str (optional)

        :param updated_at: updated_at attribute
        :type updated_at: str (optional)

        :param created_at: created_at attribute
        :type created_at: str (optional)
        """
        super(AliasConfiguration, self).__init__()
        self.alias_brn = alias_brn
        self.alias_arn = alias_arn
        self.function_name = function_name
        self.function_version = function_version
        self.name = name
        self.description = description
        self.uid = uid
        self.updated_at = updated_at
        self.created_at = created_at

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super(AliasConfiguration, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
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
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AliasConfiguration

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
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
        return self
