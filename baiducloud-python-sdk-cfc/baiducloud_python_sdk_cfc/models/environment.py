# -*- coding: utf-8 -*-
"""
Environment information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Environment(AbstractModel):
    """
    Environment
    """

    def __init__(self, variables=None):
        """
        Initialize Environment instance.

        :param variables: 环境变量参数。
        :type variables: Dict[str, str] (optional)
        """
        super(Environment, self).__init__()
        self.variables = variables

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super(Environment, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.variables is not None:
            result['Variables'] = self.variables
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Environment

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Variables') is not None:
            self.variables = m.get('Variables')
        return self
