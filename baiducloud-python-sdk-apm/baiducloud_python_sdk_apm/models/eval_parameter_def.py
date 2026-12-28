"""
EvalParameterDef information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalParameterDef(AbstractModel):
    """
    EvalParameterDef
    """

    def __init__(self, name=None, label=None, type=None, required=None, options=None, default_values=None):
        """
        Initialize EvalParameterDef instance.

        :param name: 评估参数名称。
        :type name: str (optional)

        :param label: 参数标签，与name一致。
        :type label: str (optional)

        :param type: 参数控件类型，当前为 INPUT。
        :type type: str (optional)

        :param required: 该参数是否必填，固定为true。
        :type required: bool (optional)

        :param options: 可选的参数值。
        :type options: List[str] (optional)

        :param default_values: 参数默认值列表。
        :type default_values: List[str] (optional)
        """
        super().__init__()
        self.name = name
        self.label = label
        self.type = type
        self.required = required
        self.options = options
        self.default_values = default_values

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
        if self.label is not None:
            result['label'] = self.label
        if self.type is not None:
            result['type'] = self.type
        if self.required is not None:
            result['required'] = self.required
        if self.options is not None:
            result['options'] = self.options
        if self.default_values is not None:
            result['defaultValues'] = self.default_values
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalParameterDef

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('label') is not None:
            self.label = m.get('label')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('required') is not None:
            self.required = m.get('required')
        if m.get('options') is not None:
            self.options = m.get('options')
        if m.get('defaultValues') is not None:
            self.default_values = m.get('defaultValues')
        return self
