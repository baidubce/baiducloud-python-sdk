# -*- coding: utf-8 -*-
"""
Request entity for CreateAliasRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateAliasRequest(AbstractModel):
    """
    Request entity for CreateAliasRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, function_version, name, description=None):
        """
        Initialize CreateAliasRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param function_version: 别名指向函数版本 ($LATEST\\|[0-9]+)
        :type function_version: str (required)

        :param name: 别名名称 (?!^[0-9]+$)([a-zA-Z0-9-_]+)
        :type name: str (required)

        :param description: 别名描述
        :type description: str (optional)
        """
        super(CreateAliasRequest, self).__init__()
        self.function_name = function_name
        self.function_version = function_version
        self.name = name
        self.description = description

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(CreateAliasRequest, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.function_version is not None:
            result['FunctionVersion'] = self.function_version
        if self.name is not None:
            result['Name'] = self.name
        if self.description is not None:
            result['Description'] = self.description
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
        if m.get('FunctionVersion') is not None:
            self.function_version = m.get('FunctionVersion')
        if m.get('Name') is not None:
            self.name = m.get('Name')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        return self
