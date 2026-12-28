"""
ScoreConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ScoreConfig(AbstractModel):
    """
    ScoreConfig
    """

    def __init__(
        self,
        score_config_id=None,
        name=None,
        source=None,
        state=None,
        data_type=None,
        updated_timestamp=None,
        description=None,
        rule=None,
        enum_values=None,
        multi_select=None,
        min=None,
        max=None,
    ):
        """
        Initialize ScoreConfig instance.

        :param score_config_id: 评分项配置 ID。
        :type score_config_id: str (optional)

        :param name: 标注表单显示的名称。
        :type name: str (optional)

        :param source: 配置来源，BUILTIN（系统预置）或 CUSTOM（自定义）。
        :type source: str (optional)

        :param state: 评分项状态，ACTIVE（正常）或 ARCHIVED（已归档）。
        :type state: str (optional)

        :param data_type: 评分类型。enum 为枚举，number 为数值，boolean 为布尔，text 为文本。
        :type data_type: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param description: 评分项说明，已填写时返回。
        :type description: str (optional)

        :param rule: 判定逻辑，已填写时返回，供评分项列表和标注表单展示。
        :type rule: str (optional)

        :param enum_values: 可选的字符串值。
        :type enum_values: List[str] (optional)

        :param multi_select: 是否允许多选。
        :type multi_select: bool (optional)

        :param min: 数值评分下限，仅 number 类型适用。
        :type min: float (optional)

        :param max: 数值评分上限，仅 number 类型适用。
        :type max: float (optional)
        """
        super().__init__()
        self.score_config_id = score_config_id
        self.name = name
        self.source = source
        self.state = state
        self.data_type = data_type
        self.updated_timestamp = updated_timestamp
        self.description = description
        self.rule = rule
        self.enum_values = enum_values
        self.multi_select = multi_select
        self.min = min
        self.max = max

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
        if self.score_config_id is not None:
            result['scoreConfigId'] = self.score_config_id
        if self.name is not None:
            result['name'] = self.name
        if self.source is not None:
            result['source'] = self.source
        if self.state is not None:
            result['state'] = self.state
        if self.data_type is not None:
            result['dataType'] = self.data_type
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.description is not None:
            result['description'] = self.description
        if self.rule is not None:
            result['rule'] = self.rule
        if self.enum_values is not None:
            result['enumValues'] = self.enum_values
        if self.multi_select is not None:
            result['multiSelect'] = self.multi_select
        if self.min is not None:
            result['min'] = self.min
        if self.max is not None:
            result['max'] = self.max
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ScoreConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('scoreConfigId') is not None:
            self.score_config_id = m.get('scoreConfigId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('dataType') is not None:
            self.data_type = m.get('dataType')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('rule') is not None:
            self.rule = m.get('rule')
        if m.get('enumValues') is not None:
            self.enum_values = m.get('enumValues')
        if m.get('multiSelect') is not None:
            self.multi_select = m.get('multiSelect')
        if m.get('min') is not None:
            self.min = m.get('min')
        if m.get('max') is not None:
            self.max = m.get('max')
        return self
