"""
TaskSimpleInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TaskSimpleInfo(AbstractModel):
    """
    TaskSimpleInfo
    """

    def __init__(self, task_id=None, name=None, running_status=None):
        """
        Initialize TaskSimpleInfo instance.

        :param task_id: 任务ID
        :type task_id: str (optional)

        :param name: 任务名称
        :type name: str (optional)

        :param running_status: 运行状态，取值见 [RunningStatus](#runningstatus) 枚举
        :type running_status: str (optional)
        """
        super().__init__()
        self.task_id = task_id
        self.name = name
        self.running_status = running_status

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
        if self.task_id is not None:
            result['taskID'] = self.task_id
        if self.name is not None:
            result['name'] = self.name
        if self.running_status is not None:
            result['runningStatus'] = self.running_status
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TaskSimpleInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskID') is not None:
            self.task_id = m.get('taskID')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('runningStatus') is not None:
            self.running_status = m.get('runningStatus')
        return self
