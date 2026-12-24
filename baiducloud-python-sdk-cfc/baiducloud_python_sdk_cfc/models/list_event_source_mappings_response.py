"""
Response model for ListEventSourceMappingsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.event_source_mapping import EventSourceMapping


class ListEventSourceMappingsResponse(BceResponse):
    """
    ListEventSourceMappingsResponse
    """

    def __init__(self, event_source_mappings=None, next_marker=None):
        """
        Initialize ListEventSourceMappingsResponse response.

        :param event_source_mappings: 事件源映射列表，无结果时返回空数组。
        :type event_source_mappings: List[EventSourceMapping] (optional)

        :param next_marker: 下一页起始标记。最后一页不返回该字段。
        :type next_marker: str (optional)
        """
        super().__init__()
        self.event_source_mappings = event_source_mappings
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
        if self.event_source_mappings is not None:
            result['EventSourceMappings'] = [i.to_dict() for i in self.event_source_mappings]
        if self.next_marker is not None:
            result['NextMarker'] = self.next_marker
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListEventSourceMappingsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('EventSourceMappings') is not None:
            self.event_source_mappings = [EventSourceMapping().from_dict(i) for i in m.get('EventSourceMappings')]
        if m.get('NextMarker') is not None:
            self.next_marker = m.get('NextMarker')
        return self
