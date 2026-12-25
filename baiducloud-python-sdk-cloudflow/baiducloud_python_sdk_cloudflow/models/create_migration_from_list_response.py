"""
Response model for CreateMigrationFromListResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CreateMigrationFromListResponse(BceResponse):
    """
    CreateMigrationFromListResponse
    """

    def __init__(self, success=None, result=None, result_task_id=None):
        """
        Initialize CreateMigrationFromListResponse response.

        :param success: 请求是否成功
        :type success: bool (optional)

        :param result: 结果对象
        :type result: object (optional)

        :param result_task_id: 创建的任务ID列表
        :type result_task_id: List[str] (optional)
        """
        super().__init__()
        self.success = success
        self.result = result
        self.result_task_id = result_task_id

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
        if self.success is not None:
            result['success'] = self.success
        if self.result is not None:
            result['result'] = self.result
        if self.result_task_id is not None:
            result['result.taskID'] = self.result_task_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateMigrationFromListResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('result.taskID') is not None:
            self.result_task_id = m.get('result.taskID')
        return self
