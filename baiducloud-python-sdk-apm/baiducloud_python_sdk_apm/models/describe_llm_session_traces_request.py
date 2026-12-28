"""
Request entity for DescribeLLMSessionTracesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeLLMSessionTracesRequest(AbstractModel):
    """
    Request entity for DescribeLLMSessionTracesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, begin_datetime, end_datetime, session_id, marker=None):
        """
        Initialize DescribeLLMSessionTracesRequest request entity.

        :param begin_datetime: 查询开始时间，UTC，精确到秒，例如 2026-12-01T08:00:00Z。
        :type begin_datetime: str (required)

        :param end_datetime: 查询结束时间，UTC，格式与 beginDatetime 相同。建议晚于开始时间。
        :type end_datetime: str (required)

        :param session_id: 会话 ID，取自会话列表返回的 sessionId。本接口的请求字段以大写 ID 结尾。
        :type session_id: str (required)

        :param marker: 翻页游标。首页省略，后续页传入前一页返回的 nextMarker，并保持时间和筛选条件不变。
        :type marker: str (optional)
        """
        super().__init__()
        self.begin_datetime = begin_datetime
        self.end_datetime = end_datetime
        self.session_id = session_id
        self.marker = marker

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.begin_datetime is not None:
            result['beginDatetime'] = self.begin_datetime
        if self.end_datetime is not None:
            result['endDatetime'] = self.end_datetime
        if self.session_id is not None:
            result['sessionID'] = self.session_id
        if self.marker is not None:
            result['marker'] = self.marker
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeLLMSessionTracesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('beginDatetime') is not None:
            self.begin_datetime = m.get('beginDatetime')
        if m.get('endDatetime') is not None:
            self.end_datetime = m.get('endDatetime')
        if m.get('sessionID') is not None:
            self.session_id = m.get('sessionID')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        return self
