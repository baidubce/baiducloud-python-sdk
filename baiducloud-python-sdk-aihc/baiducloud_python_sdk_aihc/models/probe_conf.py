"""
ProbeConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.probe_handler_conf import ProbeHandlerConf


class ProbeConf(AbstractModel):
    """
    ProbeConf
    """

    def __init__(
        self,
        initial_delay_seconds=None,
        timeout_seconds=None,
        period_seconds=None,
        success_threshold=None,
        failure_threshold=None,
        handler=None,
    ):
        """
        Initialize ProbeConf instance.

        :param initial_delay_seconds: 必填。初始化检查延时，大于等于0
        :type initial_delay_seconds: int (optional)

        :param timeout_seconds: 必填。检查超时时长，大于等于1
        :type timeout_seconds: int (optional)

        :param period_seconds: 必填。轮询检查时间间隔，大于等于1
        :type period_seconds: int (optional)

        :param success_threshold: 必填。连接成功次数阈值,超过该值可被认为成功，大于等于1,livenessProbe和startupProbe必须是1
        :type success_threshold: int (optional)

        :param failure_threshold: 必填。连接失败次数阈值,超过该值可被认为失败，大于等于1
        :type failure_threshold: int (optional)

        :param handler: handler attribute
        :type handler: ProbeHandlerConf (optional)
        """
        super().__init__()
        self.initial_delay_seconds = initial_delay_seconds
        self.timeout_seconds = timeout_seconds
        self.period_seconds = period_seconds
        self.success_threshold = success_threshold
        self.failure_threshold = failure_threshold
        self.handler = handler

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
        if self.initial_delay_seconds is not None:
            result['initialDelaySeconds'] = self.initial_delay_seconds
        if self.timeout_seconds is not None:
            result['timeoutSeconds'] = self.timeout_seconds
        if self.period_seconds is not None:
            result['periodSeconds'] = self.period_seconds
        if self.success_threshold is not None:
            result['successThreshold'] = self.success_threshold
        if self.failure_threshold is not None:
            result['failureThreshold'] = self.failure_threshold
        if self.handler is not None:
            result['handler'] = self.handler.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ProbeConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('initialDelaySeconds') is not None:
            self.initial_delay_seconds = m.get('initialDelaySeconds')
        if m.get('timeoutSeconds') is not None:
            self.timeout_seconds = m.get('timeoutSeconds')
        if m.get('periodSeconds') is not None:
            self.period_seconds = m.get('periodSeconds')
        if m.get('successThreshold') is not None:
            self.success_threshold = m.get('successThreshold')
        if m.get('failureThreshold') is not None:
            self.failure_threshold = m.get('failureThreshold')
        if m.get('handler') is not None:
            self.handler = ProbeHandlerConf().from_dict(m.get('handler'))
        return self
