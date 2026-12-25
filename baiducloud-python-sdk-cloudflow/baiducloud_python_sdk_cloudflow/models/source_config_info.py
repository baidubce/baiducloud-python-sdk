"""
SourceConfigInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


from baiducloud_python_sdk_core.annotation import host


class SourceConfigInfo(AbstractModel):
    """
    SourceConfigInfo
    """

    def __init__(
        self,
        provider=None,
        endpoint=None,
        region=None,
        bucket=None,
        prefix=None,
        object_begin_time=None,
        object_end_time=None,
        url_list=None,
        keep_path=None,
    ):
        """
        Initialize SourceConfigInfo instance.

        :param provider: 源端Provider
        :type provider: str (optional)

        :param endpoint: 源端Endpoint
        :type endpoint: str (optional)

        :param region: 源端Region
        :type region: str (optional)

        :param bucket: 源端Bucket
        :type bucket: str (optional)

        :param prefix: 源端前缀
        :type prefix: str (optional)

        :param object_begin_time: 对象最早修改时间（Unix时间戳，秒）
        :type object_begin_time: int (optional)

        :param object_end_time: 对象最晚修改时间（Unix时间戳，秒）
        :type object_end_time: int (optional)

        :param url_list: URL列表（HTTP Provider）
        :type url_list: str (optional)

        :param keep_path: 是否保留路径
        :type keep_path: int (optional)
        """
        super().__init__()
        self.provider = provider
        self.endpoint = endpoint
        self.region = region
        self._bucket = bucket
        self.prefix = prefix
        self.object_begin_time = object_begin_time
        self.object_end_time = object_end_time
        self.url_list = url_list
        self.keep_path = keep_path

    @property
    @host
    def bucket(self):
        """源端Bucket"""
        return self._bucket

    @bucket.setter
    def bucket(self, value):
        """Set bucket value"""
        self._bucket = value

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
        if self.provider is not None:
            result['provider'] = self.provider
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint
        if self.region is not None:
            result['region'] = self.region
        if self.bucket is not None:
            result['bucket'] = self.bucket
        if self.prefix is not None:
            result['prefix'] = self.prefix
        if self.object_begin_time is not None:
            result['objectBeginTime'] = self.object_begin_time
        if self.object_end_time is not None:
            result['objectEndTime'] = self.object_end_time
        if self.url_list is not None:
            result['urlList'] = self.url_list
        if self.keep_path is not None:
            result['keepPath'] = self.keep_path
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SourceConfigInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('provider') is not None:
            self.provider = m.get('provider')
        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('bucket') is not None:
            self.bucket = m.get('bucket')
        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')
        if m.get('objectBeginTime') is not None:
            self.object_begin_time = m.get('objectBeginTime')
        if m.get('objectEndTime') is not None:
            self.object_end_time = m.get('objectEndTime')
        if m.get('urlList') is not None:
            self.url_list = m.get('urlList')
        if m.get('keepPath') is not None:
            self.keep_path = m.get('keepPath')
        return self
