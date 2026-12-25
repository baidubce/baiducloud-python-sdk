"""
DestinationConfigInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


from baiducloud_python_sdk_core.annotation import host


class DestinationConfigInfo(AbstractModel):
    """
    DestinationConfigInfo
    """

    def __init__(
        self,
        provider=None,
        bucket=None,
        prefix=None,
        region=None,
        endpoint=None,
        acl=None,
        storage_class=None,
        rename_mode=None,
    ):
        """
        Initialize DestinationConfigInfo instance.

        :param provider: 目标端Provider
        :type provider: str (optional)

        :param bucket: 目标端Bucket
        :type bucket: str (optional)

        :param prefix: 目标端前缀
        :type prefix: str (optional)

        :param region: 目标端Region
        :type region: str (optional)

        :param endpoint: 目标端Endpoint
        :type endpoint: str (optional)

        :param acl: 目标端ACL
        :type acl: str (optional)

        :param storage_class: 目标端存储类型
        :type storage_class: str (optional)

        :param rename_mode: rename_mode attribute
        :type rename_mode: str (optional)
        """
        super().__init__()
        self.provider = provider
        self._bucket = bucket
        self.prefix = prefix
        self.region = region
        self.endpoint = endpoint
        self.acl = acl
        self.storage_class = storage_class
        self.rename_mode = rename_mode

    @property
    @host
    def bucket(self):
        """目标端Bucket"""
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
        if self.bucket is not None:
            result['bucket'] = self.bucket
        if self.prefix is not None:
            result['prefix'] = self.prefix
        if self.region is not None:
            result['region'] = self.region
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint
        if self.acl is not None:
            result['acl'] = self.acl
        if self.storage_class is not None:
            result['storageClass'] = self.storage_class
        if self.rename_mode is not None:
            result['renameMode'] = self.rename_mode
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DestinationConfigInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('provider') is not None:
            self.provider = m.get('provider')
        if m.get('bucket') is not None:
            self.bucket = m.get('bucket')
        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')
        if m.get('acl') is not None:
            self.acl = m.get('acl')
        if m.get('storageClass') is not None:
            self.storage_class = m.get('storageClass')
        if m.get('renameMode') is not None:
            self.rename_mode = m.get('renameMode')
        return self
