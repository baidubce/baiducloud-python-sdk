"""
Request entity for RetrieveExecutionHistoryResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class RetrieveExecutionHistoryResponse(BceResponse):
    """
    RetrieveExecutionHistoryResponse
    """

    def __init__(
        self,
        events=None,
        events_cost_time=None,
        events_event_detail=None,
        events_event_id=None,
        events_execution_id=None,
        events_state_name=None,
        events_time=None,
        events_type=None,
    ):
        """
        Initialize RetrieveExecutionHistoryResponse response.

        :param events: 执行历史列表；每项包含以下字段
        :type events: List[Dict[str, str]] (optional)

        :param events_cost_time: 事件耗时，单位毫秒
        :type events_cost_time: int (optional)

        :param events_event_detail: 事件详情 JSON 字符串
        :type events_event_detail: str (optional)

        :param events_event_id: 事件 ID
        :type events_event_id: str (optional)

        :param events_execution_id: 执行 ID
        :type events_execution_id: str (optional)

        :param events_state_name: 状态名称
        :type events_state_name: str (optional)

        :param events_time: 事件时间戳，单位毫秒
        :type events_time: int (optional)

        :param events_type: 事件类型
        :type events_type: str (optional)
        """
        super().__init__()
        self.events = events
        self.events_cost_time = events_cost_time
        self.events_event_detail = events_event_detail
        self.events_event_id = events_event_id
        self.events_execution_id = events_execution_id
        self.events_state_name = events_state_name
        self.events_time = events_time
        self.events_type = events_type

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
        if self.events is not None:
            result['events'] = self.events
        if self.events_cost_time is not None:
            result['events[].costTime'] = self.events_cost_time
        if self.events_event_detail is not None:
            result['events[].eventDetail'] = self.events_event_detail
        if self.events_event_id is not None:
            result['events[].eventId'] = self.events_event_id
        if self.events_execution_id is not None:
            result['events[].executionId'] = self.events_execution_id
        if self.events_state_name is not None:
            result['events[].stateName'] = self.events_state_name
        if self.events_time is not None:
            result['events[].time'] = self.events_time
        if self.events_type is not None:
            result['events[].type'] = self.events_type
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RetrieveExecutionHistoryResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('events') is not None:
            self.events = m.get('events')
        if m.get('events[].costTime') is not None:
            self.events_cost_time = m.get('events[].costTime')
        if m.get('events[].eventDetail') is not None:
            self.events_event_detail = m.get('events[].eventDetail')
        if m.get('events[].eventId') is not None:
            self.events_event_id = m.get('events[].eventId')
        if m.get('events[].executionId') is not None:
            self.events_execution_id = m.get('events[].executionId')
        if m.get('events[].stateName') is not None:
            self.events_state_name = m.get('events[].stateName')
        if m.get('events[].time') is not None:
            self.events_time = m.get('events[].time')
        if m.get('events[].type') is not None:
            self.events_type = m.get('events[].type')
        return self
