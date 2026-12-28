"""
ExperimentScoreDelta information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExperimentScoreDelta(AbstractModel):
    """
    ExperimentScoreDelta
    """

    def __init__(self, id=None, delta=None, op=None):
        """
        Initialize ExperimentScoreDelta instance.

        :param id: 评估器 ID，省略时比较综合归一化得分。
        :type id: str (optional)

        :param delta: 对比实验归一化得分减去基准实验归一化得分的阈值，必填，范围为 -1 到 1。
        :type delta: float (optional)

        :param op: 必填，> 表示分差大于阈值，< 表示分差小于阈值。
        :type op: str (optional)
        """
        super().__init__()
        self.id = id
        self.delta = delta
        self.op = op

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
        if self.id is not None:
            result['id'] = self.id
        if self.delta is not None:
            result['delta'] = self.delta
        if self.op is not None:
            result['op'] = self.op
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentScoreDelta

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('delta') is not None:
            self.delta = m.get('delta')
        if m.get('op') is not None:
            self.op = m.get('op')
        return self
