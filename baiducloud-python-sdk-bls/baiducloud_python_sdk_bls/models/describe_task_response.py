"""
Request entity for DescribeTaskResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_bls.models.task_detail import TaskDetail


class DescribeTaskResponse(BceResponse):
    """
    DescribeTaskResponse
    """

    def __init__(self, task=None):
        """
        Initialize DescribeTaskResponse response.

        :param task: task field
        :type task: TaskDetail (optional)
        """
        super().__init__()
        self.task = task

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
        if self.task is not None:
            result['task'] = self.task.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeTaskResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('task') is not None:
            self.task = TaskDetail().from_dict(m.get('task'))
        return self
