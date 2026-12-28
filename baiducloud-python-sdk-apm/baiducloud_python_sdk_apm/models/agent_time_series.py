"""
AgentTimeSeries information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.metric_dimension import MetricDimension


class AgentTimeSeries(AbstractModel):
    """
    AgentTimeSeries
    """

    def __init__(self, metric=None, dimensions=None, data=None):
        """
        Initialize AgentTimeSeries instance.

        :param metric: 指标名。
        :type metric: str (optional)

        :param dimensions: dimensions attribute
        :type dimensions: List[MetricDimension] (optional)

        :param data: 数据点列表。每个点依次为 Unix 秒级时间戳和指标值。
        :type data: List[List[float]] (optional)
        """
        super().__init__()
        self.metric = metric
        self.dimensions = dimensions
        self.data = data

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
        if self.metric is not None:
            result['metric'] = self.metric
        if self.dimensions is not None:
            result['dimensions'] = [i.to_dict() for i in self.dimensions]
        if self.data is not None:
            result['data'] = self.data
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AgentTimeSeries

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('metric') is not None:
            self.metric = m.get('metric')
        if m.get('dimensions') is not None:
            self.dimensions = [MetricDimension().from_dict(i) for i in m.get('dimensions')]
        if m.get('data') is not None:
            self.data = m.get('data')
        return self
