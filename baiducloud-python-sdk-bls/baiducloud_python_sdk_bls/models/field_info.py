"""
FieldInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class FieldInfo(AbstractModel):
    """
    FieldInfo
    """

    def __init__(self, field_name=None, field_type=None, field_value=None):
        """
        Initialize FieldInfo instance.

        :param field_name: 字段名。JSON 和键值解析使用日志中的键；正则和分隔解析不赋值，返回空串
        :type field_name: str (optional)

        :param field_type: 字段类型，取值为 `string`、`int`、`float`、`bool`
        :type field_type: str (optional)

        :param field_value: 字段值，类型随 `fieldType` 变化
        :type field_value: object (optional)
        """
        super().__init__()
        self.field_name = field_name
        self.field_type = field_type
        self.field_value = field_value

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
        if self.field_name is not None:
            result['fieldName'] = self.field_name
        if self.field_type is not None:
            result['fieldType'] = self.field_type
        if self.field_value is not None:
            result['fieldValue'] = self.field_value
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: FieldInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('fieldName') is not None:
            self.field_name = m.get('fieldName')
        if m.get('fieldType') is not None:
            self.field_type = m.get('fieldType')
        if m.get('fieldValue') is not None:
            self.field_value = m.get('fieldValue')
        return self
