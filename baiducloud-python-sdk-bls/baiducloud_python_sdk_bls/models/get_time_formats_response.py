"""
Request entity for GetTimeFormatsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GetTimeFormatsResponse(BceResponse):
    """
    GetTimeFormatsResponse
    """

    def __init__(self, time_formats=None):
        """
        Initialize GetTimeFormatsResponse response.

        :param time_formats: 支持的文件名时间格式，按字符串升序返回。格式清单由服务端配置文件决定
        :type time_formats: List[str] (optional)
        """
        super().__init__()
        self.time_formats = time_formats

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
        if self.time_formats is not None:
            result['timeFormats'] = self.time_formats
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetTimeFormatsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('timeFormats') is not None:
            self.time_formats = m.get('timeFormats')
        return self
