"""
ExistedOption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExistedOption(AbstractModel):
    """
    ExistedOption
    """

    def __init__(self, existed_task=None, task_id=None):
        """
        Initialize ExistedOption instance.

        :param existed_task: 必填。是否重试已有诊断任务
        :type existed_task: bool (optional)

        :param task_id: 必填。重试的诊断任务 ID
        :type task_id: str (optional)
        """
        super().__init__()
        self.existed_task = existed_task
        self.task_id = task_id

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
        if self.existed_task is not None:
            result['existedTask'] = self.existed_task
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExistedOption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('existedTask') is not None:
            self.existed_task = m.get('existedTask')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self
