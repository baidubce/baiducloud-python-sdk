"""
Response model for GetMigrationResultResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GetMigrationResultResponse(BceResponse):
    """
    GetMigrationResultResponse
    """

    def __init__(self, success=None, result=None, result_fail_object_list_urls=None):
        """
        Initialize GetMigrationResultResponse response.

        :param success: 请求是否成功
        :type success: bool (optional)

        :param result: 结果对象
        :type result: object (optional)

        :param result_fail_object_list_urls: 失败对象列表文件的预签名下载URL数组
        :type result_fail_object_list_urls: List[str] (optional)
        """
        super().__init__()
        self.success = success
        self.result = result
        self.result_fail_object_list_urls = result_fail_object_list_urls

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
        if self.result_fail_object_list_urls is not None:
            result['result.failObjectListURLs'] = self.result_fail_object_list_urls
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetMigrationResultResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('result.failObjectListURLs') is not None:
            self.result_fail_object_list_urls = m.get('result.failObjectListURLs')
        return self
