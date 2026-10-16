# -*- coding: utf-8 -*-
"""Response model for the execution history API."""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.execution_history_event import ExecutionHistoryEvent


class GetExecutionHistoryResponse(BceResponse):
    """Execution history response."""

    def __init__(self, events=None, execution_name=None):
        super(GetExecutionHistoryResponse, self).__init__()
        self.events = events
        self.execution_name = execution_name

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super(GetExecutionHistoryResponse, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.events is not None:
            result['events'] = [event.to_dict() for event in self.events]
        if self.execution_name is not None:
            result['executionName'] = self.execution_name
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetExecutionHistoryResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('events') is not None:
            self.events = [ExecutionHistoryEvent().from_dict(event)
                           for event in m.get('events')]
        if m.get('executionName') is not None:
            self.execution_name = m.get('executionName')
        return self
