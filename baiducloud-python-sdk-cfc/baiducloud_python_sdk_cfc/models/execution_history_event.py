# -*- coding: utf-8 -*-
"""Execution history event model."""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExecutionHistoryEvent(AbstractModel):
    """An event returned by the execution history API."""

    def __init__(self, cost_time=None, event_detail=None, event_id=None,
                 execution_id=None, state_name=None, time=None, var_type=None):
        super(ExecutionHistoryEvent, self).__init__()
        self.cost_time = cost_time
        self.event_detail = event_detail
        self.event_id = event_id
        self.execution_id = execution_id
        self.state_name = state_name
        self.time = time
        self.var_type = var_type

    def to_dict(self):
        """Convert this event to a dictionary."""
        _map = super(ExecutionHistoryEvent, self).to_dict()
        if _map is not None:
            return _map
        result = {}
        fields = (
            ('costTime', self.cost_time),
            ('eventDetail', self.event_detail),
            ('eventId', self.event_id),
            ('executionId', self.execution_id),
            ('stateName', self.state_name),
            ('time', self.time),
            ('type', self.var_type),
        )
        for name, value in fields:
            if value is not None:
                result[name] = value
        return result

    def from_dict(self, m):
        """Populate this event from a dictionary."""
        m = m or {}
        self.cost_time = m.get('costTime')
        self.event_detail = m.get('eventDetail')
        self.event_id = m.get('eventId')
        self.execution_id = m.get('executionId')
        self.state_name = m.get('stateName')
        self.time = m.get('time')
        self.var_type = m.get('type')
        return self
