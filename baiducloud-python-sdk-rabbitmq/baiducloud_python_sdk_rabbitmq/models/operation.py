"""
Operation information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Operation(AbstractModel):
    """
    Operation
    """

    def __init__(
        self,
        action_id=None,
        name=None,
        status=None,
        operation_id=None,
        type=None,
        state=None,
        process=None,
        schedule=None,
        started=None,
        create_time=None,
        start_time=None,
        end_time=None,
    ):
        """
        Initialize Operation instance.

        :param action_id: 所属任务 ID。
        :type action_id: str (optional)

        :param name: 所属任务名称。
        :type name: str (optional)

        :param status: 所属任务的状态。请查看 `state` 判断本次操作的执行结果。
        :type status: str (optional)

        :param operation_id: 操作 ID。调用「获取操作详情」时，请同时传入所属任务的 `actionId`。
        :type operation_id: str (optional)

        :param type: 操作类型，例如 `SUSPEND_CLUSTER`。
        :type type: str (optional)

        :param state: 操作状态，例如 `RUNNING`、`FINISHED` 或 `FAILED`。
        :type state: str (optional)

        :param process: 操作进度百分比。执行失败时也可能为 `100`，请结合 `state` 判断执行结果。
        :type process: int (optional)

        :param schedule: 调度方式，`EXECUTE` 表示执行，`SUSPEND` 表示暂停。
        :type schedule: str (optional)

        :param started: started attribute
        :type started: bool (optional)

        :param create_time: 操作创建时间，使用 UTC 时间。
        :type create_time: str (optional)

        :param start_time: 操作开始时间，使用 UTC 时间。未设置时省略。
        :type start_time: str (optional)

        :param end_time: 操作结束时间，使用 UTC 时间。尚未结束时可省略。
        :type end_time: str (optional)
        """
        super().__init__()
        self.action_id = action_id
        self.name = name
        self.status = status
        self.operation_id = operation_id
        self.type = type
        self.state = state
        self.process = process
        self.schedule = schedule
        self.started = started
        self.create_time = create_time
        self.start_time = start_time
        self.end_time = end_time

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
        if self.action_id is not None:
            result['actionId'] = self.action_id
        if self.name is not None:
            result['name'] = self.name
        if self.status is not None:
            result['status'] = self.status
        if self.operation_id is not None:
            result['operationId'] = self.operation_id
        if self.type is not None:
            result['type'] = self.type
        if self.state is not None:
            result['state'] = self.state
        if self.process is not None:
            result['process'] = self.process
        if self.schedule is not None:
            result['schedule'] = self.schedule
        if self.started is not None:
            result['started'] = self.started
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Operation

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('actionId') is not None:
            self.action_id = m.get('actionId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('operationId') is not None:
            self.operation_id = m.get('operationId')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('process') is not None:
            self.process = m.get('process')
        if m.get('schedule') is not None:
            self.schedule = m.get('schedule')
        if m.get('started') is not None:
            self.started = m.get('started')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        return self
