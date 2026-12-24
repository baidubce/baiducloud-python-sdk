"""
MetricBasedScaleConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.scale_indicators import ScaleIndicators


class MetricBasedScaleConf(AbstractModel):
    """
    MetricBasedScaleConf
    """

    def __init__(
        self,
        enable=None,
        min_instances=None,
        max_instances=None,
        scale_indicators=None,
        scale_out_duration=None,
        scale_in_duration=None,
    ):
        """
        Initialize MetricBasedScaleConf instance.

        :param enable: 选填。是否开启按指标扩缩容，默认false
        :type enable: bool (optional)

        :param min_instances: 开启时必填。最小实例数，>=1
        :type min_instances: int (optional)

        :param max_instances: 开启时必填。最大实例数，>=minInstances
        :type max_instances: int (optional)

        :param scale_indicators: scale_indicators attribute
        :type scale_indicators: ScaleIndicators (optional)

        :param scale_out_duration: 选填。扩容稳定窗口，单位秒，>=0
        :type scale_out_duration: int (optional)

        :param scale_in_duration: 选填。缩容稳定窗口，单位秒，>=0
        :type scale_in_duration: int (optional)
        """
        super().__init__()
        self.enable = enable
        self.min_instances = min_instances
        self.max_instances = max_instances
        self.scale_indicators = scale_indicators
        self.scale_out_duration = scale_out_duration
        self.scale_in_duration = scale_in_duration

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
        if self.enable is not None:
            result['enable'] = self.enable
        if self.min_instances is not None:
            result['minInstances'] = self.min_instances
        if self.max_instances is not None:
            result['maxInstances'] = self.max_instances
        if self.scale_indicators is not None:
            result['scaleIndicators'] = self.scale_indicators.to_dict()
        if self.scale_out_duration is not None:
            result['scaleOutDuration'] = self.scale_out_duration
        if self.scale_in_duration is not None:
            result['scaleInDuration'] = self.scale_in_duration
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MetricBasedScaleConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')
        if m.get('minInstances') is not None:
            self.min_instances = m.get('minInstances')
        if m.get('maxInstances') is not None:
            self.max_instances = m.get('maxInstances')
        if m.get('scaleIndicators') is not None:
            self.scale_indicators = ScaleIndicators().from_dict(m.get('scaleIndicators'))
        if m.get('scaleOutDuration') is not None:
            self.scale_out_duration = m.get('scaleOutDuration')
        if m.get('scaleInDuration') is not None:
            self.scale_in_duration = m.get('scaleInDuration')
        return self
