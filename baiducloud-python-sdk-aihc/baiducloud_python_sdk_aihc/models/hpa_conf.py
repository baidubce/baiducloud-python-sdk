"""
HPAConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.time_based_scale_conf import TimeBasedScaleConf

from baiducloud_python_sdk_aihc.models.metric_based_scale_conf import MetricBasedScaleConf


class HPAConf(AbstractModel):
    """
    HPAConf
    """

    def __init__(self, time_based=None, metric_based=None):
        """
        Initialize HPAConf instance.

        :param time_based: time_based attribute
        :type time_based: TimeBasedScaleConf (optional)

        :param metric_based: metric_based attribute
        :type metric_based: MetricBasedScaleConf (optional)
        """
        super().__init__()
        self.time_based = time_based
        self.metric_based = metric_based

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
        if self.time_based is not None:
            result['timeBased'] = self.time_based.to_dict()
        if self.metric_based is not None:
            result['metricBased'] = self.metric_based.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: HPAConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('timeBased') is not None:
            self.time_based = TimeBasedScaleConf().from_dict(m.get('timeBased'))
        if m.get('metricBased') is not None:
            self.metric_based = MetricBasedScaleConf().from_dict(m.get('metricBased'))
        return self
