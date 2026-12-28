"""
Request entity for CreateScoreConfigRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateScoreConfigRequest(AbstractModel):
    """
    Request entity for CreateScoreConfigRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, name, data_type, enum_values=None, multi_select=None, min=None, max=None, description=None, rule=None
    ):
        """
        Initialize CreateScoreConfigRequest request entity.

        :param name: name parameter
        :type name: str (required)

        :param data_type: 评分类型。enum 为枚举，number 为数值，boolean 为布尔，text 为文本。
        :type data_type: str (required)

        :param enum_values: enum_values parameter
        :type enum_values: List[str] (optional)

        :param multi_select: 仅用于 enum。false 为单选（默认），true 为多选。
        :type multi_select: bool (optional)

        :param min: 数值评分下限，仅 number 类型适用。
        :type min: float (optional)

        :param max: 数值评分上限，仅 number 类型适用。
        :type max: float (optional)

        :param description: 评分项说明，最多 200 个字符。
        :type description: str (optional)

        :param rule: 判定逻辑，最多 200 个字符，支持多行。
        :type rule: str (optional)
        """
        super().__init__()
        self.name = name
        self.data_type = data_type
        self.enum_values = enum_values
        self.multi_select = multi_select
        self.min = min
        self.max = max
        self.description = description
        self.rule = rule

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
        if self.name is not None:
            result['name'] = self.name
        if self.data_type is not None:
            result['dataType'] = self.data_type
        if self.enum_values is not None:
            result['enumValues'] = self.enum_values
        if self.multi_select is not None:
            result['multiSelect'] = self.multi_select
        if self.min is not None:
            result['min'] = self.min
        if self.max is not None:
            result['max'] = self.max
        if self.description is not None:
            result['description'] = self.description
        if self.rule is not None:
            result['rule'] = self.rule
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateScoreConfigRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('dataType') is not None:
            self.data_type = m.get('dataType')
        if m.get('enumValues') is not None:
            self.enum_values = m.get('enumValues')
        if m.get('multiSelect') is not None:
            self.multi_select = m.get('multiSelect')
        if m.get('min') is not None:
            self.min = m.get('min')
        if m.get('max') is not None:
            self.max = m.get('max')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('rule') is not None:
            self.rule = m.get('rule')
        return self
