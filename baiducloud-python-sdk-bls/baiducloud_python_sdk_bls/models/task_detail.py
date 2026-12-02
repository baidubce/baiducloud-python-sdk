"""
TaskDetail information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.task_status import TaskStatus


class TaskDetail(AbstractModel):
    """
    TaskDetail
    """

    def __init__(self, status=None, config=None):
        """
        Initialize TaskDetail instance.

        :param status: status attribute
        :type status: TaskStatus (optional)

        :param config: config attribute
        :type config: object (optional)
        """
        super().__init__()
        self.status = status
        self.config = config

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
        if self.status is not None:
            result['status'] = self.status.to_dict()
        if self.config is not None:
            result['config'] = self.config
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TaskDetail

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('status') is not None:
            self.status = TaskStatus().from_dict(m.get('status'))
        if m.get('config') is not None:
            self.config = m.get('config')
        return self
