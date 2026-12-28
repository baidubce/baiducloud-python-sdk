"""
EvalResultParameter information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalResultParameter(AbstractModel):
    """
    EvalResultParameter
    """

    def __init__(self, name=None, value_type=None, mapping=None, values=None):
        """
        Initialize EvalResultParameter instance.

        :param name: 评估参数名称。
        :type name: str (optional)

        :param value_type: 取值方式，可选项为 STATIC - 静态值 REFERENCE - 引用被评估数据的字段。
        :type value_type: str (optional)

        :param mapping: 字段映射，valueType=REFERENCE时返回，STATIC时为空。
        :type mapping: str (optional)

        :param values: 参数本次评估的实际取值，可为多个值，取不到时为空数组。
        :type values: List[str] (optional)
        """
        super().__init__()
        self.name = name
        self.value_type = value_type
        self.mapping = mapping
        self.values = values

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
        if self.name is not None:
            result['name'] = self.name
        if self.value_type is not None:
            result['valueType'] = self.value_type
        if self.mapping is not None:
            result['mapping'] = self.mapping
        if self.values is not None:
            result['values'] = self.values
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalResultParameter

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('valueType') is not None:
            self.value_type = m.get('valueType')
        if m.get('mapping') is not None:
            self.mapping = m.get('mapping')
        if m.get('values') is not None:
            self.values = m.get('values')
        return self
