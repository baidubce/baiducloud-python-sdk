"""
FunctionArgument information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class FunctionArgument(AbstractModel):
    """
    FunctionArgument
    """

    def __init__(
        self,
        arg_name=None,
        arg_desc=None,
        arg_index=None,
        arg_value_type=None,
        arg_value_default=None,
        arg_value_scope=None,
        is_necessary=None,
    ):
        """
        Initialize FunctionArgument instance.

        :param arg_name: 参数名
        :type arg_name: str (optional)

        :param arg_desc: 参数说明
        :type arg_desc: str (optional)

        :param arg_index: 参数位置，从 1 开始
        :type arg_index: int (optional)

        :param arg_value_type: 参数值类型，例如 `String`、`Integer`
        :type arg_value_type: str (optional)

        :param arg_value_default: 默认值，无默认值时为空串
        :type arg_value_default: str (optional)

        :param arg_value_scope: arg_value_scope attribute
        :type arg_value_scope: str (optional)

        :param is_necessary: 是否必填
        :type is_necessary: bool (optional)
        """
        super().__init__()
        self.arg_name = arg_name
        self.arg_desc = arg_desc
        self.arg_index = arg_index
        self.arg_value_type = arg_value_type
        self.arg_value_default = arg_value_default
        self.arg_value_scope = arg_value_scope
        self.is_necessary = is_necessary

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.arg_name is not None:
            result['argName'] = self.arg_name
        if self.arg_desc is not None:
            result['argDesc'] = self.arg_desc
        if self.arg_index is not None:
            result['argIndex'] = self.arg_index
        if self.arg_value_type is not None:
            result['argValueType'] = self.arg_value_type
        if self.arg_value_default is not None:
            result['argValueDefault'] = self.arg_value_default
        if self.arg_value_scope is not None:
            result['argValueScope'] = self.arg_value_scope
        if self.is_necessary is not None:
            result['isNecessary'] = self.is_necessary
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: FunctionArgument

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('argName') is not None:
            self.arg_name = m.get('argName')
        if m.get('argDesc') is not None:
            self.arg_desc = m.get('argDesc')
        if m.get('argIndex') is not None:
            self.arg_index = m.get('argIndex')
        if m.get('argValueType') is not None:
            self.arg_value_type = m.get('argValueType')
        if m.get('argValueDefault') is not None:
            self.arg_value_default = m.get('argValueDefault')
        if m.get('argValueScope') is not None:
            self.arg_value_scope = m.get('argValueScope')
        if m.get('isNecessary') is not None:
            self.is_necessary = m.get('isNecessary')
        return self
