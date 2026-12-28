"""
Response model for DescribeAgentMetricDataResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.agent_time_series import AgentTimeSeries


class DescribeAgentMetricDataResponse(BceResponse):
    """
    DescribeAgentMetricDataResponse
    """

    def __init__(self, success=None, code=None, message=None, request_id=None, timeseries=None, incomplete=None):
        """
        Initialize DescribeAgentMetricDataResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param timeseries: 时序曲线列表，每个维度组合一条。
        :type timeseries: List[AgentTimeSeries] (optional)

        :param incomplete: BLS未扫完整个时间范围或查询结果被截断时为true，统计可能偏小。
        :type incomplete: bool (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.timeseries = timeseries
        self.incomplete = incomplete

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
        if self.timeseries is not None:
            result['timeseries'] = [i.to_dict() for i in self.timeseries]
        if self.incomplete is not None:
            result['incomplete'] = self.incomplete
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeAgentMetricDataResponse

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
        if m.get('timeseries') is not None:
            self.timeseries = [AgentTimeSeries().from_dict(i) for i in m.get('timeseries')]
        if m.get('incomplete') is not None:
            self.incomplete = m.get('incomplete')
        return self
