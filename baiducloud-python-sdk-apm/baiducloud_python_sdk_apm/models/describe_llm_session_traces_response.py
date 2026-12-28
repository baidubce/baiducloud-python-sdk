"""
Response model for DescribeLLMSessionTracesResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.llm_session_trace_item import LLMSessionTraceItem


class DescribeLLMSessionTracesResponse(BceResponse):
    """
    DescribeLLMSessionTracesResponse
    """

    def __init__(
        self, success=None, code=None, message=None, request_id=None, traces=None, is_truncated=None, next_marker=None
    ):
        """
        Initialize DescribeLLMSessionTracesResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 失败时返回的错误说明。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID，可用于排查问题。
        :type request_id: str (optional)

        :param traces: 当前页的 Trace，按时间升序排列。
        :type traces: List[LLMSessionTraceItem] (optional)

        :param is_truncated: 是否还有下一页。为 true 时使用 nextMarker 继续查询。
        :type is_truncated: bool (optional)

        :param next_marker: 下一页游标。没有下一页时无需使用。
        :type next_marker: str (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.traces = traces
        self.is_truncated = is_truncated
        self.next_marker = next_marker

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
        if self.traces is not None:
            result['traces'] = [i.to_dict() for i in self.traces]
        if self.is_truncated is not None:
            result['isTruncated'] = self.is_truncated
        if self.next_marker is not None:
            result['nextMarker'] = self.next_marker
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeLLMSessionTracesResponse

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
        if m.get('traces') is not None:
            self.traces = [LLMSessionTraceItem().from_dict(i) for i in m.get('traces')]
        if m.get('isTruncated') is not None:
            self.is_truncated = m.get('isTruncated')
        if m.get('nextMarker') is not None:
            self.next_marker = m.get('nextMarker')
        return self
