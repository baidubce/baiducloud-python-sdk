"""
ListSourceConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


from baiducloud_python_sdk_core.annotation import host


class ListSourceConfig(AbstractModel):
    """
    ListSourceConfig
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
        list_file_url=None,
        object_list_location=None,
        manifest_url=None,
        keep_path=None,
    ):
        """
        Initialize ListSourceConfig instance.

        :param provider: 源端Provider，取值见 [SourceProvider](#sourceprovider) 枚举
        :type provider: str (optional)

        :param ak: 源端AccessKey（Base64+RSA加密）。HTTP Provider不需要
        :type ak: str (optional)

        :param sk: 源端SecretKey（Base64+RSA加密）。HTTP Provider不需要
        :type sk: str (optional)

        :param session_token: 临时凭证的SessionToken
        :type session_token: str (optional)

        :param endpoint: 源端Endpoint
        :type endpoint: str (optional)

        :param region: 源端Region
        :type region: str (optional)

        :param bucket: 源端Bucket名称
        :type bucket: str (optional)

        :param list_file_url: 文件列表URL数组，列表中每个文件包含待迁移对象名。只有一个文件列表时也可以直接传字符串
        :type list_file_url: List[str] (optional)

        :param object_list_location: 对象列表在源端的存储前缀
        :type object_list_location: str (optional)

        :param manifest_url: Manifest文件URL
        :type manifest_url: str (optional)

        :param keep_path: 是否保留路径。0：不保留，1：保留
        :type keep_path: int (optional)
        """
        super().__init__()
        self.provider = provider
        self.ak = ak
        self.sk = sk
        self.session_token = session_token
        self.endpoint = endpoint
        self.region = region
        self._bucket = bucket
        self.list_file_url = list_file_url
        self.object_list_location = object_list_location
        self.manifest_url = manifest_url
        self.keep_path = keep_path

    @property
    @host
    def bucket(self):
        """源端Bucket名称"""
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
        if self.list_file_url is not None:
            result['listFileURL'] = self.list_file_url
        if self.object_list_location is not None:
            result['objectListLocation'] = self.object_list_location
        if self.manifest_url is not None:
            result['manifestURL'] = self.manifest_url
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
        :rtype: ListSourceConfig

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
        if m.get('listFileURL') is not None:
            self.list_file_url = m.get('listFileURL')
        if m.get('objectListLocation') is not None:
            self.object_list_location = m.get('objectListLocation')
        if m.get('manifestURL') is not None:
            self.manifest_url = m.get('manifestURL')
        if m.get('keepPath') is not None:
            self.keep_path = m.get('keepPath')
        return self
