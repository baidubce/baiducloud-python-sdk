"""
Request entity for BatchStartTasksV2Request information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_bls.models.task import Task


class BatchStartTasksV2Request(AbstractModel):
    """
    Request entity for BatchStartTasksV2Request operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, tasks):
        """
        Initialize BatchStartTasksV2Request request entity.

        :param tasks: 待启动的任务列表。列表中不存在或不属于当前租户的任务会被跳过；已经是 `Running` 的任务不重复操作
        :type tasks: List[Task] (required)
        """
        super().__init__()
        self.tasks = tasks

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.tasks is not None:
            result['tasks'] = [i.to_dict() for i in self.tasks]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BatchStartTasksV2Request

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('tasks') is not None:
            self.tasks = [Task().from_dict(i) for i in m.get('tasks')]
        return self
