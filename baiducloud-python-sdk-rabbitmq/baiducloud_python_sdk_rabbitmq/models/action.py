"""
Action information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_rabbitmq.models.operation import Operation


class Action(AbstractModel):
    """
    Action
    """

    def __init__(self, name=None, action_id=None, status=None, operations=None):
        """
        Initialize Action instance.

        :param name: 任务名称，例如 `RESUME_CLUSTER`（启动集群）和 `SUSPEND_CLUSTER`（停止集群）。
        :type name: str (optional)

        :param action_id: 任务 ID，可用于调用「获取任务详情」。
        :type action_id: str (optional)

        :param status: status attribute
        :type status: str (optional)

        :param operations: 按执行顺序排列的操作列表，包括首次操作及后续的回滚、重试记录。
        :type operations: List[Operation] (optional)
        """
        super().__init__()
        self.name = name
        self.action_id = action_id
        self.status = status
        self.operations = operations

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
        if self.name is not None:
            result['name'] = self.name
        if self.action_id is not None:
            result['actionId'] = self.action_id
        if self.status is not None:
            result['status'] = self.status
        if self.operations is not None:
            result['operations'] = [i.to_dict() for i in self.operations]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Action

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('actionId') is not None:
            self.action_id = m.get('actionId')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('operations') is not None:
            self.operations = [Operation().from_dict(i) for i in m.get('operations')]
        return self
