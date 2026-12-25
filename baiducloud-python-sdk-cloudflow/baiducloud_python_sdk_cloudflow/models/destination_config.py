"""
DestinationConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


from baiducloud_python_sdk_core.annotation import host


class DestinationConfig(AbstractModel):
    """
    DestinationConfig
    """

    def __init__(
        self,
        ak=None,
        sk=None,
        session_token=None,
        bucket=None,
        prefix=None,
        region=None,
        acl=None,
        storage_class=None,
        endpoint=None,
        provider=None,
        rename_mode=None,
        app_id=None,
        space_token=None,
    ):
        """
        Initialize DestinationConfig instance.

        :param ak: 目标端AccessKey（Base64+RSA加密）。FILESYSTEM/APAAS Provider不需要
        :type ak: str (optional)

        :param sk: 目标端SecretKey（Base64+RSA加密）。FILESYSTEM/APAAS Provider不需要
        :type sk: str (optional)

        :param session_token: 临时凭证的SessionToken
        :type session_token: str (optional)

        :param bucket: 目标端Bucket名称。FILESYSTEM Provider不需要
        :type bucket: str (optional)

        :param prefix: prefix attribute
        :type prefix: str (optional)

        :param region: 目标端Region。BOS 目标端使用公有云标准域名时可以不传，见下文「目标端 Region」
        :type region: str (optional)

        :param acl: 目标端ACL，取值见 [ACL](#acl) 枚举。FILESYSTEM/APAAS Provider忽略
        :type acl: str (optional)

        :param storage_class: storage_class attribute
        :type storage_class: str (optional)

        :param endpoint: 目标端Endpoint。FILESYSTEM Provider不需要
        :type endpoint: str (optional)

        :param provider: provider attribute
        :type provider: str (optional)

        :param rename_mode: 保存路径类型，取值见 [RenameMode](#renamemode) 枚举。不填按追加处理
        :type rename_mode: str (optional)

        :param app_id: APAAS应用ID（仅APAAS Provider使用），映射到 bucket
        :type app_id: str (optional)

        :param space_token: APAAS空间令牌（仅APAAS Provider使用）
        :type space_token: str (optional)
        """
        super().__init__()
        self.ak = ak
        self.sk = sk
        self.session_token = session_token
        self._bucket = bucket
        self.prefix = prefix
        self.region = region
        self.acl = acl
        self.storage_class = storage_class
        self.endpoint = endpoint
        self.provider = provider
        self.rename_mode = rename_mode
        self.app_id = app_id
        self.space_token = space_token

    @property
    @host
    def bucket(self):
        """目标端Bucket名称。FILESYSTEM Provider不需要"""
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
        if self.ak is not None:
            result['ak'] = self.ak
        if self.sk is not None:
            result['sk'] = self.sk
        if self.session_token is not None:
            result['sessionToken'] = self.session_token
        if self.bucket is not None:
            result['bucket'] = self.bucket
        if self.prefix is not None:
            result['prefix'] = self.prefix
        if self.region is not None:
            result['region'] = self.region
        if self.acl is not None:
            result['acl'] = self.acl
        if self.storage_class is not None:
            result['storageClass'] = self.storage_class
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint
        if self.provider is not None:
            result['provider'] = self.provider
        if self.rename_mode is not None:
            result['renameMode'] = self.rename_mode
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
        :rtype: DestinationConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('ak') is not None:
            self.ak = m.get('ak')
        if m.get('sk') is not None:
            self.sk = m.get('sk')
        if m.get('sessionToken') is not None:
            self.session_token = m.get('sessionToken')
        if m.get('bucket') is not None:
            self.bucket = m.get('bucket')
        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('acl') is not None:
            self.acl = m.get('acl')
        if m.get('storageClass') is not None:
            self.storage_class = m.get('storageClass')
        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')
        if m.get('provider') is not None:
            self.provider = m.get('provider')
        if m.get('renameMode') is not None:
            self.rename_mode = m.get('renameMode')
        if m.get('appID') is not None:
            self.app_id = m.get('appID')
        if m.get('spaceToken') is not None:
            self.space_token = m.get('spaceToken')
        return self
