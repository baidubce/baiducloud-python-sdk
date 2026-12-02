"""
Request entity for BatchAddTaskHostsV3Request information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_bls.models.instance_v3 import InstanceV3


class BatchAddTaskHostsV3Request(AbstractModel):
    """
    Request entity for BatchAddTaskHostsV3Request operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, task_id, instances):
        """
        Initialize BatchAddTaskHostsV3Request request entity.

        :param task_id: task_id parameter
        :type task_id: str (required)

        :param instances: 待添加的主机。空列表直接返回成功。主机必须属于当前租户，且采集器版本满足任务配置要求；已绑定的主机返回 409
        :type instances: List[InstanceV3] (required)
        """
        super().__init__()
        self.task_id = task_id
        self.instances = instances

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
        if self.instances is not None:
            result['instances'] = [i.to_dict() for i in self.instances]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BatchAddTaskHostsV3Request

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskID') is not None:
            self.task_id = m.get('taskID')
        if m.get('instances') is not None:
            self.instances = [InstanceV3().from_dict(i) for i in m.get('instances')]
        return self
