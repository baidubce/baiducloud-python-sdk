"""
EvalScoreField information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalScoreField(AbstractModel):
    """
    EvalScoreField
    """

    def __init__(self, data_type=None, min=None, max=None, enum_values=None, multi_select=None, rule=None):
        """
        Initialize EvalScoreField instance.

        :param data_type: 数据类型。取值为 number（数值）、boolean（布尔）、enum（枚举）或 string（短标签）。
        :type data_type: str (optional)

        :param min: 数值评分下限，仅 number 类型适用。
        :type min: float (optional)

        :param max: 数值评分上限，仅 number 类型适用。
        :type max: float (optional)

        :param enum_values: 可选枚举值，仅 dataType=enum 时返回，顺序与配置一致。
        :type enum_values: List[str] (optional)

        :param multi_select: 仅 dataType=enum 时返回。false 表示单选，true 表示多选。
        :type multi_select: bool (optional)

        :param rule: 当前生效的规则，自定义规则或该类型的默认规则。
        :type rule: str (optional)
        """
        super().__init__()
        self.data_type = data_type
        self.min = min
        self.max = max
        self.enum_values = enum_values
        self.multi_select = multi_select
        self.rule = rule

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
        if self.data_type is not None:
            result['dataType'] = self.data_type
        if self.min is not None:
            result['min'] = self.min
        if self.max is not None:
            result['max'] = self.max
        if self.enum_values is not None:
            result['enumValues'] = self.enum_values
        if self.multi_select is not None:
            result['multiSelect'] = self.multi_select
        if self.rule is not None:
            result['rule'] = self.rule
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalScoreField

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dataType') is not None:
            self.data_type = m.get('dataType')
        if m.get('min') is not None:
            self.min = m.get('min')
        if m.get('max') is not None:
            self.max = m.get('max')
        if m.get('enumValues') is not None:
            self.enum_values = m.get('enumValues')
        if m.get('multiSelect') is not None:
            self.multi_select = m.get('multiSelect')
        if m.get('rule') is not None:
            self.rule = m.get('rule')
        return self
