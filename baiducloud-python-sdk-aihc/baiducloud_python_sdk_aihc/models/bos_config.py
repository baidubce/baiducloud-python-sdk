"""
BOSConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.secret_ref import SecretRef


class BOSConfig(AbstractModel):
    """
    BOSConfig
    """

    def __init__(self, source_path=None, secret=None, version=None, region=None, cache_limit_size=None):
        """
        Initialize BOSConfig instance.

        :param source_path: 必填。BOS源路径，格式为bucket/path
        :type source_path: str (optional)

        :param secret: secret attribute
        :type secret: SecretRef (optional)

        :param version: 选填。BOSFS版本，v1或v2，与资源池安装的版本一致
        :type version: str (optional)

        :param region: 选填。Bucket所在地域
        :type region: str (optional)

        :param cache_limit_size: 选填。缓存大小上限，单位MB
        :type cache_limit_size: int (optional)
        """
        super().__init__()
        self.source_path = source_path
        self.secret = secret
        self.version = version
        self.region = region
        self.cache_limit_size = cache_limit_size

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
        if self.source_path is not None:
            result['sourcePath'] = self.source_path
        if self.secret is not None:
            result['secret'] = self.secret.to_dict()
        if self.version is not None:
            result['version'] = self.version
        if self.region is not None:
            result['region'] = self.region
        if self.cache_limit_size is not None:
            result['cacheLimitSize'] = self.cache_limit_size
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BOSConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourcePath') is not None:
            self.source_path = m.get('sourcePath')
        if m.get('secret') is not None:
            self.secret = SecretRef().from_dict(m.get('secret'))
        if m.get('version') is not None:
            self.version = m.get('version')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('cacheLimitSize') is not None:
            self.cache_limit_size = m.get('cacheLimitSize')
        return self
