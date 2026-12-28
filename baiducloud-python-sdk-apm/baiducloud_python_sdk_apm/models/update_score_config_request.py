"""
Request entity for UpdateScoreConfigRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateScoreConfigRequest(AbstractModel):
    """
    Request entity for UpdateScoreConfigRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        score_config_id,
        state=None,
        name=None,
        description=None,
        rule=None,
        enum_values=None,
        multi_select=None,
        min=None,
        max=None,
    ):
        """
        Initialize UpdateScoreConfigRequest request entity.

        :param score_config_id: 评分项配置 ID。
        :type score_config_id: str (required)

        :param state: state parameter
        :type state: str (optional)

        :param name: name parameter
        :type name: str (optional)

        :param description: 评分项说明，最多 200 个字符，传 null 或空字符串可清除。
        :type description: str (optional)

        :param rule: 新的判定逻辑，最多 200 个字符。省略保留原值，传 null、空字符串或纯空白可清除。
        :type rule: str (optional)

        :param enum_values: 仅 enum 可传，整体替换选项，至少保留一项。
        :type enum_values: List[str] (optional)

        :param multi_select: 仅 enum 可传，true 为多选，false 为单选。
        :type multi_select: bool (optional)

        :param min: 数值评分下限，仅 number 类型适用。
        :type min: float (optional)

        :param max: 数值评分上限，仅 number 类型适用。
        :type max: float (optional)
        """
        super().__init__()
        self.score_config_id = score_config_id
        self.state = state
        self.name = name
        self.description = description
        self.rule = rule
        self.enum_values = enum_values
        self.multi_select = multi_select
        self.min = min
        self.max = max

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
        if self.score_config_id is not None:
            result['scoreConfigId'] = self.score_config_id
        if self.state is not None:
            result['state'] = self.state
        if self.name is not None:
            result['name'] = self.name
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
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateScoreConfigRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('scoreConfigId') is not None:
            self.score_config_id = m.get('scoreConfigId')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('name') is not None:
            self.name = m.get('name')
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
