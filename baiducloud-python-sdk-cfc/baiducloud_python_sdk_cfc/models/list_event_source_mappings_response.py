# -*- coding: utf-8 -*-
"""List event source mappings response."""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.event_source_mapping import EventSourceMapping


class ListEventSourceMappingsResponse(BceResponse):
    """Response containing event source mappings and the next marker."""

    def __init__(self, event_source_mappings=None, next_marker=None):
        super(ListEventSourceMappingsResponse, self).__init__()
        self.event_source_mappings = event_source_mappings
        self.next_marker = next_marker

    def to_dict(self):
        """Convert the list response to a dictionary.

        :return: Dictionary containing mappings, metadata, and the next marker
        :rtype: dict
        """

        result = {}
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.event_source_mappings is not None:
            result['EventSourceMappings'] = [item.to_dict() for item in self.event_source_mappings]
        if self.next_marker is not None:
            result['NextMarker'] = self.next_marker
        return result

    def from_dict(self, m):
        """Populate the list response from a dictionary.

        :param m: Dictionary containing mappings and the next marker
        :type m: dict
        :return: This response instance populated from the dictionary
        :rtype: ListEventSourceMappingsResponse
        """

        m = m or {}
        if m.get('EventSourceMappings') is not None:
            self.event_source_mappings = [EventSourceMapping().from_dict(item)
                                          for item in m.get('EventSourceMappings')]
        self.next_marker = m.get('NextMarker')
        return self
