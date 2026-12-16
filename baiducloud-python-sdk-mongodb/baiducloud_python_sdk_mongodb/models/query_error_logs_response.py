"""
Request entity for QueryErrorLogsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_mongodb.models.error_log_record import ErrorLogRecord


class QueryErrorLogsResponse(BceResponse):
    """
    QueryErrorLogsResponse
    """

    def __init__(self, result=None, truncated=None, marker=None, next_marker=None):
        """
        Initialize QueryErrorLogsResponse response.

        :param result: 错误日志记录列表。
        :type result: List[ErrorLogRecord] (optional)

        :param truncated: 是否还有后续数据。true 表示结果被截断，需继续分页查询。
        :type truncated: bool (optional)

        :param marker: 当前请求使用的分页游标。
        :type marker: str (optional)

        :param next_marker: 下一页分页游标；truncated 为 true 时用于下一次请求的 marker。
        :type next_marker: str (optional)
        """
        super().__init__()
        self.result = result
        self.truncated = truncated
        self.marker = marker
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
        if self.result is not None:
            result['result'] = [i.to_dict() for i in self.result]
        if self.truncated is not None:
            result['truncated'] = self.truncated
        if self.marker is not None:
            result['marker'] = self.marker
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
        :rtype: QueryErrorLogsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('result') is not None:
            self.result = [ErrorLogRecord().from_dict(i) for i in m.get('result')]
        if m.get('truncated') is not None:
            self.truncated = m.get('truncated')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('nextMarker') is not None:
            self.next_marker = m.get('nextMarker')
        return self
