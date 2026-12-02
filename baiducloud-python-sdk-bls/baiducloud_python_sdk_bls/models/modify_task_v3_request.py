"""
Request entity for ModifyTaskV3Request information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ModifyTaskV3Request(AbstractModel):
    """
    Request entity for ModifyTaskV3Request operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, task_id, start=None, pause=None, delete=None):
        """
        Initialize ModifyTaskV3Request request entity.

        :param task_id: task_id parameter
        :type task_id: str (required)

        :param start: start parameter
        :type start: str (optional)

        :param pause: pause parameter
        :type pause: str (optional)

        :param delete: delete parameter
        :type delete: str (optional)
        """
        super().__init__()
        self.task_id = task_id
        self.start = start
        self.pause = pause
        self.delete = delete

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ModifyTaskV3Request

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskID') is not None:
            self.task_id = m.get('taskID')
        if m.get('start') is not None:
            self.start = m.get('start')
        if m.get('pause') is not None:
            self.pause = m.get('pause')
        if m.get('delete') is not None:
            self.delete = m.get('delete')
        return self
