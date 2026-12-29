"""
Response model for UpdateClusterDiskEncrypResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class UpdateClusterDiskEncrypResponse(BceResponse):
    """
    UpdateClusterDiskEncrypResponse
    """

    def __init__(self, success=None, workflow_id=None):
        """
        Initialize UpdateClusterDiskEncrypResponse response.

        :param success: 操作是否成功
        :type success: bool (optional)

        :param workflow_id: 创建的工作流 ID，可用于查询操作进度
        :type workflow_id: str (optional)
        """
        super().__init__()
        self.success = success
        self.workflow_id = workflow_id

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
        if self.workflow_id is not None:
            result['workflowID'] = self.workflow_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateClusterDiskEncrypResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('workflowID') is not None:
            self.workflow_id = m.get('workflowID')
        return self
