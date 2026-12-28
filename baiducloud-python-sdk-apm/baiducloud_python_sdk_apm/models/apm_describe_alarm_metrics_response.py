"""
Response model for ApmDescribeAlarmMetricsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.alarm_event_metric import AlarmEventMetric
from baiducloud_python_sdk_apm.models.alarm_event_filter import AlarmEventFilter


class ApmDescribeAlarmMetricsResponse(BceResponse):
    """
    ApmDescribeAlarmMetricsResponse
    """

    def __init__(
        self, success=None, code=None, message=None, request_id=None, metrics=None, filters=None, period_seconds=None
    ):
        """
        Initialize ApmDescribeAlarmMetricsResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param metrics: 报警规则涉及的可查询指标。
        :type metrics: List[AlarmEventMetric] (optional)

        :param filters: 所有指标共用的过滤条件。
        :type filters: List[AlarmEventFilter] (optional)

        :param period_seconds: 聚合周期，单位为秒。每个周期生成一个数据点。
        :type period_seconds: int (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.metrics = metrics
        self.filters = filters
        self.period_seconds = period_seconds

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.success is not None:
            result['success'] = self.success
        if self.code is not None:
            result['code'] = self.code
        if self.message is not None:
            result['message'] = self.message
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.metrics is not None:
            result['metrics'] = [i.to_dict() for i in self.metrics]
        if self.filters is not None:
            result['filters'] = [i.to_dict() for i in self.filters]
        if self.period_seconds is not None:
            result['periodSeconds'] = self.period_seconds
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ApmDescribeAlarmMetricsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('metrics') is not None:
            self.metrics = [AlarmEventMetric().from_dict(i) for i in m.get('metrics')]
        if m.get('filters') is not None:
            self.filters = [AlarmEventFilter().from_dict(i) for i in m.get('filters')]
        if m.get('periodSeconds') is not None:
            self.period_seconds = m.get('periodSeconds')
        return self
