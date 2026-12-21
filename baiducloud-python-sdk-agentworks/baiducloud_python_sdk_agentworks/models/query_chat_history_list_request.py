"""
Request entity for QueryChatHistoryListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryChatHistoryListRequest(AbstractModel):
    """
    Request entity for QueryChatHistoryListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, session_id, marker=None, max_keys=None, order=None, kinds=None):
        """
        Initialize QueryChatHistoryListRequest request entity.

        :param session_id: 会话 ID。
        :type session_id: str (required)

        :param marker: 上一页返回的 nextMarker，首页不传。
        :type marker: str (optional)

        :param max_keys: 单页条数，1~200，默认 50。
        :type max_keys: int (optional)

        :param order: asc 或 desc，默认 desc（从最新开始）。
        :type order: str (optional)

        :param kinds: 只返回指定类型，不传表示全部。可选值见下方记录类型表。
        :type kinds: List[str] (optional)
        """
        super().__init__()
        self.session_id = session_id
        self.marker = marker
        self.max_keys = max_keys
        self.order = order
        self.kinds = kinds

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
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.marker is not None:
            result['marker'] = self.marker
        if self.max_keys is not None:
            result['maxKeys'] = self.max_keys
        if self.order is not None:
            result['order'] = self.order
        if self.kinds is not None:
            result['kinds'] = self.kinds
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryChatHistoryListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('maxKeys') is not None:
            self.max_keys = m.get('maxKeys')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('kinds') is not None:
            self.kinds = m.get('kinds')
        return self
