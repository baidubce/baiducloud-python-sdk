"""
LogFile information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class LogFile(AbstractModel):
    """
    LogFile
    """

    def __init__(
        self,
        name=None,
        start_time=None,
        end_time=None,
        size=None,
        download_url=None,
        download_expires=None,
        download_expire_time=None,
    ):
        """
        Initialize LogFile instance.

        :param name: 日志文件名
        :type name: str (optional)

        :param start_time: 文件记录开始时间，格式为yyyy-MM-ddTHH:mm:ssZ
        :type start_time: str (optional)

        :param end_time: 文件记录结束时间，格式为yyyy-MM-ddTHH:mm:ssZ
        :type end_time: str (optional)

        :param size: 文件大小，单位Byte
        :type size: int (optional)

        :param download_url: 日志文件下载地址
        :type download_url: str (optional)

        :param download_expires: 下载地址有效期，默认86400秒
        :type download_expires: int (optional)

        :param download_expire_time: 下载地址失效时间，格式为yyyy-MM-ddTHH:mm:ssZ
        :type download_expire_time: str (optional)
        """
        super().__init__()
        self.name = name
        self.start_time = start_time
        self.end_time = end_time
        self.size = size
        self.download_url = download_url
        self.download_expires = download_expires
        self.download_expire_time = download_expire_time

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
        if self.name is not None:
            result['name'] = self.name
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.size is not None:
            result['size'] = self.size
        if self.download_url is not None:
            result['downloadUrl'] = self.download_url
        if self.download_expires is not None:
            result['downloadExpires'] = self.download_expires
        if self.download_expire_time is not None:
            result['downloadExpireTime'] = self.download_expire_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: LogFile

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('size') is not None:
            self.size = m.get('size')
        if m.get('downloadUrl') is not None:
            self.download_url = m.get('downloadUrl')
        if m.get('downloadExpires') is not None:
            self.download_expires = m.get('downloadExpires')
        if m.get('downloadExpireTime') is not None:
            self.download_expire_time = m.get('downloadExpireTime')
        return self
