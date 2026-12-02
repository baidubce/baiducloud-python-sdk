"""
Request entity for ListTaskResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_bls.models.task_status import TaskStatus


class ListTaskResponse(BceResponse):
    """
    ListTaskResponse
    """

    def __init__(self, total_size=None, offset=None, size=None, tasks=None):
        """
        Initialize ListTaskResponse response.

        :param total_size: 符合条件的任务总数
        :type total_size: int (optional)

        :param offset: 本次查询使用的偏移
        :type offset: int (optional)

        :param size: 本次实际返回的任务条数
        :type size: int (optional)

        :param tasks: 任务状态列表
        :type tasks: List[TaskStatus] (optional)
        """
        super().__init__()
        self.total_size = total_size
        self.offset = offset
        self.size = size
        self.tasks = tasks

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
        if self.total_size is not None:
            result['totalSize'] = self.total_size
        if self.offset is not None:
            result['offset'] = self.offset
        if self.size is not None:
            result['size'] = self.size
        if self.tasks is not None:
            result['tasks'] = [i.to_dict() for i in self.tasks]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListTaskResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('totalSize') is not None:
            self.total_size = m.get('totalSize')
        if m.get('offset') is not None:
            self.offset = m.get('offset')
        if m.get('size') is not None:
            self.size = m.get('size')
        if m.get('tasks') is not None:
            self.tasks = [TaskStatus().from_dict(i) for i in m.get('tasks')]
        return self
