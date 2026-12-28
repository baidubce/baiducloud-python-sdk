"""
Response model for DescribeTrajectoryResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DescribeTrajectoryResponse(BceResponse):
    """
    DescribeTrajectoryResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        trace_id=None,
        session_id=None,
        start_time=None,
        end_time=None,
        entry_service_name=None,
        user_id=None,
        duration=None,
        step_count=None,
        input_tokens=None,
        output_tokens=None,
        total_tokens=None,
        error_count=None,
        span_count=None,
        llm_call_count=None,
        service_names=None,
        models=None,
        tools=None,
        tool_call_count=None,
        input=None,
        output=None,
        trajectory=None,
    ):
        """
        Initialize DescribeTrajectoryResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param trace_id: trace ID。
        :type trace_id: str (optional)

        :param session_id: session ID。
        :type session_id: str (optional)

        :param start_time: 轨迹开始时间，使用 UTC 时间，精确到毫秒。
        :type start_time: str (optional)

        :param end_time: 结束时间，UTC时间。
        :type end_time: str (optional)

        :param entry_service_name: 入口应用名称。
        :type entry_service_name: str (optional)

        :param user_id: 用户ID。
        :type user_id: str (optional)

        :param duration: 执行耗时，单位为毫秒。
        :type duration: int (optional)

        :param step_count: 总步骤数。
        :type step_count: int (optional)

        :param input_tokens: 输入token数。
        :type input_tokens: int (optional)

        :param output_tokens: 输出token数。
        :type output_tokens: int (optional)

        :param total_tokens: 总token数。
        :type total_tokens: int (optional)

        :param error_count: 错误span个数。
        :type error_count: int (optional)

        :param span_count: span 个数。
        :type span_count: int (optional)

        :param llm_call_count: 大模型调用个数。
        :type llm_call_count: int (optional)

        :param service_names: 包含的service列表。
        :type service_names: List[str] (optional)

        :param models: 访问的模型列表。
        :type models: List[str] (optional)

        :param tools: 使用的工具列表。
        :type tools: List[str] (optional)

        :param tool_call_count: 工具调用次数。
        :type tool_call_count: int (optional)

        :param input: 输入。
        :type input: str (optional)

        :param output: 输出。
        :type output: str (optional)

        :param trajectory: ATIF 格式的轨迹内容，包括 Agent 信息、步骤和汇总指标。
        :type trajectory: Dict[str, object] (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.trace_id = trace_id
        self.session_id = session_id
        self.start_time = start_time
        self.end_time = end_time
        self.entry_service_name = entry_service_name
        self.user_id = user_id
        self.duration = duration
        self.step_count = step_count
        self.input_tokens = input_tokens
        self.output_tokens = output_tokens
        self.total_tokens = total_tokens
        self.error_count = error_count
        self.span_count = span_count
        self.llm_call_count = llm_call_count
        self.service_names = service_names
        self.models = models
        self.tools = tools
        self.tool_call_count = tool_call_count
        self.input = input
        self.output = output
        self.trajectory = trajectory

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
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.entry_service_name is not None:
            result['entryServiceName'] = self.entry_service_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        if self.duration is not None:
            result['duration'] = self.duration
        if self.step_count is not None:
            result['stepCount'] = self.step_count
        if self.input_tokens is not None:
            result['inputTokens'] = self.input_tokens
        if self.output_tokens is not None:
            result['outputTokens'] = self.output_tokens
        if self.total_tokens is not None:
            result['totalTokens'] = self.total_tokens
        if self.error_count is not None:
            result['errorCount'] = self.error_count
        if self.span_count is not None:
            result['spanCount'] = self.span_count
        if self.llm_call_count is not None:
            result['llmCallCount'] = self.llm_call_count
        if self.service_names is not None:
            result['serviceNames'] = self.service_names
        if self.models is not None:
            result['models'] = self.models
        if self.tools is not None:
            result['tools'] = self.tools
        if self.tool_call_count is not None:
            result['toolCallCount'] = self.tool_call_count
        if self.input is not None:
            result['input'] = self.input
        if self.output is not None:
            result['output'] = self.output
        if self.trajectory is not None:
            result['trajectory'] = self.trajectory
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeTrajectoryResponse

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
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('entryServiceName') is not None:
            self.entry_service_name = m.get('entryServiceName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('stepCount') is not None:
            self.step_count = m.get('stepCount')
        if m.get('inputTokens') is not None:
            self.input_tokens = m.get('inputTokens')
        if m.get('outputTokens') is not None:
            self.output_tokens = m.get('outputTokens')
        if m.get('totalTokens') is not None:
            self.total_tokens = m.get('totalTokens')
        if m.get('errorCount') is not None:
            self.error_count = m.get('errorCount')
        if m.get('spanCount') is not None:
            self.span_count = m.get('spanCount')
        if m.get('llmCallCount') is not None:
            self.llm_call_count = m.get('llmCallCount')
        if m.get('serviceNames') is not None:
            self.service_names = m.get('serviceNames')
        if m.get('models') is not None:
            self.models = m.get('models')
        if m.get('tools') is not None:
            self.tools = m.get('tools')
        if m.get('toolCallCount') is not None:
            self.tool_call_count = m.get('toolCallCount')
        if m.get('input') is not None:
            self.input = m.get('input')
        if m.get('output') is not None:
            self.output = m.get('output')
        if m.get('trajectory') is not None:
            self.trajectory = m.get('trajectory')
        return self
