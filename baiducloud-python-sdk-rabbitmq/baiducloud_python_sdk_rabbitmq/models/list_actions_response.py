"""
Response model for ListActionsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_rabbitmq.models.action import Action


class ListActionsResponse(BceResponse):
    """
    ListActionsResponse
    """

    def __init__(self, marker=None, is_truncated=None, next_marker=None, max_keys=None, actions=None):
        """
        Initialize ListActionsResponse response.

        :param marker: 本次请求传入的分页游标。请求中省略 `marker` 时不返回。
        :type marker: str (optional)

        :param is_truncated: 是否还有下一页。为 `false` 时结束翻页。
        :type is_truncated: bool (optional)

        :param next_marker: 下一页的分页游标，仅在 `isTruncated` 为 `true` 时返回。
        :type next_marker: str (optional)

        :param max_keys: 本次请求指定的每页数量上限，未指定时为 `1000`。
        :type max_keys: int (optional)

        :param actions: 当前页的任务列表。没有匹配的记录时返回空数组。
        :type actions: List[Action] (optional)
        """
        super().__init__()
        self.marker = marker
        self.is_truncated = is_truncated
        self.next_marker = next_marker
        self.max_keys = max_keys
        self.actions = actions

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
        if self.marker is not None:
            result['marker'] = self.marker
        if self.is_truncated is not None:
            result['isTruncated'] = self.is_truncated
        if self.next_marker is not None:
            result['nextMarker'] = self.next_marker
        if self.max_keys is not None:
            result['maxKeys'] = self.max_keys
        if self.actions is not None:
            result['actions'] = [i.to_dict() for i in self.actions]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListActionsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('isTruncated') is not None:
            self.is_truncated = m.get('isTruncated')
        if m.get('nextMarker') is not None:
            self.next_marker = m.get('nextMarker')
        if m.get('maxKeys') is not None:
            self.max_keys = m.get('maxKeys')
        if m.get('actions') is not None:
            self.actions = [Action().from_dict(i) for i in m.get('actions')]
        return self
