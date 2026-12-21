"""
Request entity for QueryChatHistoryListResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_agentworks.models.message_resp import MessageResp


class QueryChatHistoryListResponse(BceResponse):
    """
    QueryChatHistoryListResponse
    """

    def __init__(self, history_status=None, list=None, is_truncated=None, next_marker=None):
        """
        Initialize QueryChatHistoryListResponse response.

        :param history_status: 记录状态：空串表示该会话不录制；RECORDED 表示可查；PURGED 表示已过保留期被清理。
        :type history_status: str (optional)

        :param list: 记录列表，每项结构见 MessageResp。
        :type list: List[MessageResp] (optional)

        :param is_truncated: 是否还有下一页。
        :type is_truncated: bool (optional)

        :param next_marker: 下一页游标。
        :type next_marker: str (optional)
        """
        super().__init__()
        self.history_status = history_status
        self.list = list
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
        if self.history_status is not None:
            result['historyStatus'] = self.history_status
        if self.list is not None:
            result['list'] = [i.to_dict() for i in self.list]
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
        :rtype: QueryChatHistoryListResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('historyStatus') is not None:
            self.history_status = m.get('historyStatus')
        if m.get('list') is not None:
            self.list = [MessageResp().from_dict(i) for i in m.get('list')]
        if m.get('isTruncated') is not None:
            self.is_truncated = m.get('isTruncated')
        if m.get('nextMarker') is not None:
            self.next_marker = m.get('nextMarker')
        return self
