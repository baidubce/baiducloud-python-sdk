"""
LLMUser information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class LLMUser(AbstractModel):
    """
    LLMUser
    """

    def __init__(
        self,
        user_id=None,
        session_count=None,
        trace_count=None,
        span_count=None,
        llm_call_count=None,
        input_tokens=None,
        output_tokens=None,
        total_tokens=None,
        duration_seconds=None,
        last_active_time=None,
    ):
        """
        Initialize LLMUser instance.

        :param user_id: 业务系统上报的用户 ID。
        :type user_id: str (optional)

        :param session_count: 去重后的会话数。
        :type session_count: int (optional)

        :param trace_count: Trace 数量。
        :type trace_count: int (optional)

        :param span_count: Span 数量。
        :type span_count: int (optional)

        :param llm_call_count: 大模型调用次数。
        :type llm_call_count: int (optional)

        :param input_tokens: 输入 Token 数。
        :type input_tokens: int (optional)

        :param output_tokens: 输出 Token 数。
        :type output_tokens: int (optional)

        :param total_tokens: Token 总数。
        :type total_tokens: int (optional)

        :param duration_seconds: 该用户的 Trace 累计耗时，单位为秒。
        :type duration_seconds: float (optional)

        :param last_active_time: 最近一次活动的 UTC 时间，无活动记录时为空字符串。
        :type last_active_time: str (optional)
        """
        super().__init__()
        self.user_id = user_id
        self.session_count = session_count
        self.trace_count = trace_count
        self.span_count = span_count
        self.llm_call_count = llm_call_count
        self.input_tokens = input_tokens
        self.output_tokens = output_tokens
        self.total_tokens = total_tokens
        self.duration_seconds = duration_seconds
        self.last_active_time = last_active_time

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
        if self.user_id is not None:
            result['userId'] = self.user_id
        if self.session_count is not None:
            result['sessionCount'] = self.session_count
        if self.trace_count is not None:
            result['traceCount'] = self.trace_count
        if self.span_count is not None:
            result['spanCount'] = self.span_count
        if self.llm_call_count is not None:
            result['llmCallCount'] = self.llm_call_count
        if self.input_tokens is not None:
            result['inputTokens'] = self.input_tokens
        if self.output_tokens is not None:
            result['outputTokens'] = self.output_tokens
        if self.total_tokens is not None:
            result['totalTokens'] = self.total_tokens
        if self.duration_seconds is not None:
            result['durationSeconds'] = self.duration_seconds
        if self.last_active_time is not None:
            result['lastActiveTime'] = self.last_active_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: LLMUser

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        if m.get('sessionCount') is not None:
            self.session_count = m.get('sessionCount')
        if m.get('traceCount') is not None:
            self.trace_count = m.get('traceCount')
        if m.get('spanCount') is not None:
            self.span_count = m.get('spanCount')
        if m.get('llmCallCount') is not None:
            self.llm_call_count = m.get('llmCallCount')
        if m.get('inputTokens') is not None:
            self.input_tokens = m.get('inputTokens')
        if m.get('outputTokens') is not None:
            self.output_tokens = m.get('outputTokens')
        if m.get('totalTokens') is not None:
            self.total_tokens = m.get('totalTokens')
        if m.get('durationSeconds') is not None:
            self.duration_seconds = m.get('durationSeconds')
        if m.get('lastActiveTime') is not None:
            self.last_active_time = m.get('lastActiveTime')
        return self
