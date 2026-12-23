"""
Cluster information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_rabbitmq.models.tag import Tag


class Cluster(AbstractModel):
    """
    Cluster
    """

    def __init__(
        self,
        cluster_id=None,
        cluster_sid=None,
        name=None,
        region=None,
        type=None,
        mode=None,
        state=None,
        rabbitmq_version=None,
        zone_names=None,
        payment=None,
        public_access_enabled=None,
        authentication_modes=None,
        tags=None,
        create_time=None,
        expire_time=None,
    ):
        """
        Initialize Cluster instance.

        :param cluster_id: 集群 ID，可用于查询集群详情。
        :type cluster_id: str (optional)

        :param cluster_sid: 集群短 ID。调用需要集群 ID 的接口时，请使用 `clusterId`。
        :type cluster_sid: str (optional)

        :param name: 集群名称。
        :type name: str (optional)

        :param region: 所属地域，例如 `bj`。
        :type region: str (optional)

        :param type: 集群类型，当前为 `PROVISIONED`。
        :type type: str (optional)

        :param mode: 部署模式，取值为 `HP` 或 `HA`。
        :type mode: str (optional)

        :param state: 集群当前状态，例如 `NEW`（新建）、`ACTIVE`（服务中）或 `PRE_UPDATING`（准备变更）。
        :type state: str (optional)

        :param rabbitmq_version: RabbitMQ 版本号。
        :type rabbitmq_version: str (optional)

        :param zone_names: zone_names attribute
        :type zone_names: List[str] (optional)

        :param payment: 付费方式，取值为 `Postpaid` 或 `Prepaid`。
        :type payment: str (optional)

        :param public_access_enabled: 是否已开启公网访问。
        :type public_access_enabled: bool (optional)

        :param authentication_modes: 集群的认证方式列表，例如 `[\"SASL_PLAIN\"]`。
        :type authentication_modes: List[str] (optional)

        :param tags: 集群标签列表。没有标签时返回空数组。
        :type tags: List[Tag] (optional)

        :param create_time: 创建时间，使用 UTC 时间，例如 `2026-12-19T16:21:56Z`。
        :type create_time: str (optional)

        :param expire_time: 到期时间，使用 UTC 时间。没有到期时间时返回空字符串。
        :type expire_time: str (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.cluster_sid = cluster_sid
        self.name = name
        self.region = region
        self.type = type
        self.mode = mode
        self.state = state
        self.rabbitmq_version = rabbitmq_version
        self.zone_names = zone_names
        self.payment = payment
        self.public_access_enabled = public_access_enabled
        self.authentication_modes = authentication_modes
        self.tags = tags
        self.create_time = create_time
        self.expire_time = expire_time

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
        if self.cluster_id is not None:
            result['clusterId'] = self.cluster_id
        if self.cluster_sid is not None:
            result['clusterSid'] = self.cluster_sid
        if self.name is not None:
            result['name'] = self.name
        if self.region is not None:
            result['region'] = self.region
        if self.type is not None:
            result['type'] = self.type
        if self.mode is not None:
            result['mode'] = self.mode
        if self.state is not None:
            result['state'] = self.state
        if self.rabbitmq_version is not None:
            result['rabbitmqVersion'] = self.rabbitmq_version
        if self.zone_names is not None:
            result['zoneNames'] = self.zone_names
        if self.payment is not None:
            result['payment'] = self.payment
        if self.public_access_enabled is not None:
            result['publicAccessEnabled'] = self.public_access_enabled
        if self.authentication_modes is not None:
            result['authenticationModes'] = self.authentication_modes
        if self.tags is not None:
            result['tags'] = [i.to_dict() for i in self.tags]
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.expire_time is not None:
            result['expireTime'] = self.expire_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Cluster

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')
        if m.get('clusterSid') is not None:
            self.cluster_sid = m.get('clusterSid')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('rabbitmqVersion') is not None:
            self.rabbitmq_version = m.get('rabbitmqVersion')
        if m.get('zoneNames') is not None:
            self.zone_names = m.get('zoneNames')
        if m.get('payment') is not None:
            self.payment = m.get('payment')
        if m.get('publicAccessEnabled') is not None:
            self.public_access_enabled = m.get('publicAccessEnabled')
        if m.get('authenticationModes') is not None:
            self.authentication_modes = m.get('authenticationModes')
        if m.get('tags') is not None:
            self.tags = [Tag().from_dict(i) for i in m.get('tags')]
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('expireTime') is not None:
            self.expire_time = m.get('expireTime')
        return self
