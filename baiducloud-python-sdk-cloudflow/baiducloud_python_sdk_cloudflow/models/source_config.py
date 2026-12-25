"""
SourceConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


from baiducloud_python_sdk_core.annotation import host


class SourceConfig(AbstractModel):
    """
    SourceConfig
    """

    def __init__(
        self,
        provider=None,
        ak=None,
        sk=None,
        session_token=None,
        endpoint=None,
        region=None,
        bucket=None,
        prefixes=None,
        object_begin_time=None,
        object_end_time=None,
        url_list=None,
        keep_path=None,
        share_code=None,
        share_link=None,
        app_id=None,
        space_token=None,
    ):
        """
        Initialize SourceConfig instance.

        :param provider: 源端Provider，取值见 [SourceProvider](#sourceprovider) 枚举
        :type provider: str (optional)

        :param ak: ak attribute
        :type ak: str (optional)

        :param sk: sk attribute
        :type sk: str (optional)

        :param session_token: 临时凭证的SessionToken
        :type session_token: str (optional)

        :param endpoint: 源端Endpoint。HTTP/BOSSHARE/FILESYSTEM Provider不需要
        :type endpoint: str (optional)

        :param region: 源端Region
        :type region: str (optional)

        :param bucket: 源端Bucket名称。HTTP/BOSSHARE Provider不需要
        :type bucket: str (optional)

        :param prefixes: 源端前缀列表，只迁移匹配前缀的对象。只有一个前缀时也可以直接传字符串
        :type prefixes: List[str] (optional)

        :param object_begin_time: 对象最早修改时间过滤（Unix时间戳，秒）。需与 objectEndTime 同时提供且小于它；不启用则两者都不传
        :type object_begin_time: int (optional)

        :param object_end_time: 对象最晚修改时间过滤（Unix时间戳，秒）。需与 objectBeginTime 同时提供；不启用则两者都不传
        :type object_end_time: int (optional)

        :param url_list: URL列表（仅HTTP Provider使用）
        :type url_list: str (optional)

        :param keep_path: 是否保留路径。0：不保留，1：保留
        :type keep_path: int (optional)

        :param share_code: BOS分享提取码（仅BOSSHARE Provider使用）
        :type share_code: str (optional)

        :param share_link: BOS分享链接（仅BOSSHARE Provider使用）
        :type share_link: str (optional)

        :param app_id: APAAS应用ID（仅APAAS Provider使用），映射到 bucket
        :type app_id: str (optional)

        :param space_token: APAAS空间令牌（仅APAAS Provider使用）
        :type space_token: str (optional)
        """
        super().__init__()
        self.provider = provider
        self.ak = ak
        self.sk = sk
        self.session_token = session_token
        self.endpoint = endpoint
        self.region = region
        self._bucket = bucket
        self.prefixes = prefixes
        self.object_begin_time = object_begin_time
        self.object_end_time = object_end_time
        self.url_list = url_list
        self.keep_path = keep_path
        self.share_code = share_code
        self.share_link = share_link
        self.app_id = app_id
        self.space_token = space_token

    @property
    @host
    def bucket(self):
        """源端Bucket名称。HTTP/BOSSHARE Provider不需要"""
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
        if self.ak is not None:
            result['ak'] = self.ak
        if self.sk is not None:
            result['sk'] = self.sk
        if self.session_token is not None:
            result['sessionToken'] = self.session_token
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint
        if self.region is not None:
            result['region'] = self.region
        if self.bucket is not None:
            result['bucket'] = self.bucket
        if self.prefixes is not None:
            result['prefixes'] = self.prefixes
        if self.object_begin_time is not None:
            result['objectBeginTime'] = self.object_begin_time
        if self.object_end_time is not None:
            result['objectEndTime'] = self.object_end_time
        if self.url_list is not None:
            result['urlList'] = self.url_list
        if self.keep_path is not None:
            result['keepPath'] = self.keep_path
        if self.share_code is not None:
            result['shareCode'] = self.share_code
        if self.share_link is not None:
            result['shareLink'] = self.share_link
        if self.app_id is not None:
            result['appID'] = self.app_id
        if self.space_token is not None:
            result['spaceToken'] = self.space_token
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SourceConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('provider') is not None:
            self.provider = m.get('provider')
        if m.get('ak') is not None:
            self.ak = m.get('ak')
        if m.get('sk') is not None:
            self.sk = m.get('sk')
        if m.get('sessionToken') is not None:
            self.session_token = m.get('sessionToken')
        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('bucket') is not None:
            self.bucket = m.get('bucket')
        if m.get('prefixes') is not None:
            self.prefixes = m.get('prefixes')
        if m.get('objectBeginTime') is not None:
            self.object_begin_time = m.get('objectBeginTime')
        if m.get('objectEndTime') is not None:
            self.object_end_time = m.get('objectEndTime')
        if m.get('urlList') is not None:
            self.url_list = m.get('urlList')
        if m.get('keepPath') is not None:
            self.keep_path = m.get('keepPath')
        if m.get('shareCode') is not None:
            self.share_code = m.get('shareCode')
        if m.get('shareLink') is not None:
            self.share_link = m.get('shareLink')
        if m.get('appID') is not None:
            self.app_id = m.get('appID')
        if m.get('spaceToken') is not None:
            self.space_token = m.get('spaceToken')
        return self
