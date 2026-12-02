"""
ProfilingSection information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ProfilingSection(AbstractModel):
    """
    ProfilingSection
    """

    def __init__(self, name=None, count=None, total_millis=None, average_micros=None, share_pct=None):
        """
        Initialize ProfilingSection instance.

        :param name: 阶段名，如 `mask`、`drain`
        :type name: str (optional)

        :param count: 该阶段执行次数
        :type count: int (optional)

        :param total_millis: 累计耗时（毫秒）
        :type total_millis: float (optional)

        :param average_micros: 单次平均耗时（微秒）
        :type average_micros: float (optional)

        :param share_pct: 占全部阶段总耗时的百分比，范围 0 到 100
        :type share_pct: float (optional)
        """
        super().__init__()
        self.name = name
        self.count = count
        self.total_millis = total_millis
        self.average_micros = average_micros
        self.share_pct = share_pct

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
        if self.count is not None:
            result['count'] = self.count
        if self.total_millis is not None:
            result['totalMillis'] = self.total_millis
        if self.average_micros is not None:
            result['averageMicros'] = self.average_micros
        if self.share_pct is not None:
            result['sharePct'] = self.share_pct
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ProfilingSection

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('count') is not None:
            self.count = m.get('count')
        if m.get('totalMillis') is not None:
            self.total_millis = m.get('totalMillis')
        if m.get('averageMicros') is not None:
            self.average_micros = m.get('averageMicros')
        if m.get('sharePct') is not None:
            self.share_pct = m.get('sharePct')
        return self
