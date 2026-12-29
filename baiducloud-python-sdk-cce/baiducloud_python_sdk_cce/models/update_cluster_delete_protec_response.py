"""
Response model for UpdateClusterDeleteProtecResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class UpdateClusterDeleteProtecResponse(BceResponse):
    """
    UpdateClusterDeleteProtecResponse
    """

    def __init__(self, success=None, forbid_delete=None):
        """
        Initialize UpdateClusterDeleteProtecResponse response.

        :param success: 请求是否成功
        :type success: bool (optional)

        :param forbid_delete: 集群删除保护状态，true 为打开，false 为关闭
        :type forbid_delete: bool (optional)
        """
        super().__init__()
        self.success = success
        self.forbid_delete = forbid_delete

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
        if self.forbid_delete is not None:
            result['forbidDelete'] = self.forbid_delete
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateClusterDeleteProtecResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('forbidDelete') is not None:
            self.forbid_delete = m.get('forbidDelete')
        return self
