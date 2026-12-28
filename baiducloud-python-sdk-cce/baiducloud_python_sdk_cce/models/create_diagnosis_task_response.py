"""
Response model for CreateDiagnosisTaskResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CreateDiagnosisTaskResponse(BceResponse):
    """
    CreateDiagnosisTaskResponse
    """

    def __init__(self, task_id=None):
        """
        Initialize CreateDiagnosisTaskResponse response.

        :param task_id: 诊断任务 ID
        :type task_id: str (optional)
        """
        super().__init__()
        self.task_id = task_id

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
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateDiagnosisTaskResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self
