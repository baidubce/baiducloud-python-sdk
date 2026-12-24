"""
ExecutionHistoryEvent information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExecutionHistoryEvent(AbstractModel):
    """
    ExecutionHistoryEvent
    """

    def __init__(
        self,
        cost_time=None,
        event_detail=None,
        event_id=None,
        execution_id=None,
        state_name=None,
        time=None,
        type=None,
    ):
        """
        Initialize ExecutionHistoryEvent instance.

        :param cost_time: 当前事件耗时，单位为毫秒。
        :type cost_time: int (optional)

        :param event_detail: 事件详情字符串，内容随事件类型而变化。
        :type event_detail: str (optional)

        :param event_id: 事件编号，使用字符串表示。
        :type event_id: str (optional)

        :param execution_id: 所属执行的唯一标识。
        :type execution_id: str (optional)

        :param state_name: 对应的工作流状态名称，无关联状态时为空字符串。
        :type state_name: str (optional)

        :param time: 事件发生的 Unix 时间戳，单位为毫秒。
        :type time: int (optional)

        :param type: 事件类型，例如 ExecutionStarted 或 ExecutionSucceed。
        :type type: str (optional)
        """
        super().__init__()
        self.cost_time = cost_time
        self.event_detail = event_detail
        self.event_id = event_id
        self.execution_id = execution_id
        self.state_name = state_name
        self.time = time
        self.type = type

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.cost_time is not None:
            result['costTime'] = self.cost_time
        if self.event_detail is not None:
            result['eventDetail'] = self.event_detail
        if self.event_id is not None:
            result['eventId'] = self.event_id
        if self.execution_id is not None:
            result['executionId'] = self.execution_id
        if self.state_name is not None:
            result['stateName'] = self.state_name
        if self.time is not None:
            result['time'] = self.time
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExecutionHistoryEvent

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('costTime') is not None:
            self.cost_time = m.get('costTime')
        if m.get('eventDetail') is not None:
            self.event_detail = m.get('eventDetail')
        if m.get('eventId') is not None:
            self.event_id = m.get('eventId')
        if m.get('executionId') is not None:
            self.execution_id = m.get('executionId')
        if m.get('stateName') is not None:
            self.state_name = m.get('stateName')
        if m.get('time') is not None:
            self.time = m.get('time')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self
