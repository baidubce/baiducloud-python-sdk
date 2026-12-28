"""
AlarmEventMetric information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AlarmEventMetric(AbstractModel):
    """
    AlarmEventMetric
    """

    def __init__(
        self, name=None, display_name=None, threshold=None, unit=None, display_threshold=None, display_unit=None
    ):
        """
        Initialize AlarmEventMetric instance.

        :param name: 查询指标数据使用的指标名。
        :type name: str (optional)

        :param display_name: 与 locale 对应的展示名称。
        :type display_name: str (optional)

        :param threshold: 指标原始阈值。无固定阈值时可为 null。
        :type threshold: float (optional)

        :param unit: 原始阈值单位。
        :type unit: str (optional)

        :param display_threshold: 按展示单位换算后的阈值。无固定阈值时可为 null。
        :type display_threshold: float (optional)

        :param display_unit: 展示单位，例如 ms。
        :type display_unit: str (optional)
        """
        super().__init__()
        self.name = name
        self.display_name = display_name
        self.threshold = threshold
        self.unit = unit
        self.display_threshold = display_threshold
        self.display_unit = display_unit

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
        if self.display_name is not None:
            result['displayName'] = self.display_name
        if self.threshold is not None:
            result['threshold'] = self.threshold
        if self.unit is not None:
            result['unit'] = self.unit
        if self.display_threshold is not None:
            result['displayThreshold'] = self.display_threshold
        if self.display_unit is not None:
            result['displayUnit'] = self.display_unit
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AlarmEventMetric

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')
        if m.get('threshold') is not None:
            self.threshold = m.get('threshold')
        if m.get('unit') is not None:
            self.unit = m.get('unit')
        if m.get('displayThreshold') is not None:
            self.display_threshold = m.get('displayThreshold')
        if m.get('displayUnit') is not None:
            self.display_unit = m.get('displayUnit')
        return self
