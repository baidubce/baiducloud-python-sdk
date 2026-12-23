"""
ProvisionedInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_rabbitmq.models.billing_info import BillingInfo


class ProvisionedInfo(AbstractModel):
    """
    ProvisionedInfo
    """

    def __init__(
        self,
        rabbitmq_version=None,
        vpc_id=None,
        subnet_ids=None,
        zone_names=None,
        security_group_ids=None,
        node_type=None,
        number_of_broker_nodes=None,
        deploy_set_enabled=None,
        storage_type=None,
        storage_size=None,
        public_access_enabled=None,
        authentication_modes=None,
        encryption_in_transit=None,
        messaging_protocols=None,
        billing=None,
        admin_username=None,
    ):
        """
        Initialize ProvisionedInfo instance.

        :param rabbitmq_version: RabbitMQ 版本号。
        :type rabbitmq_version: str (optional)

        :param vpc_id: 集群所在的虚拟私有云（VPC）ID。
        :type vpc_id: str (optional)

        :param subnet_ids: 集群使用的子网 ID 列表。
        :type subnet_ids: List[str] (optional)

        :param zone_names: zone_names attribute
        :type zone_names: List[str] (optional)

        :param security_group_ids: 集群当前绑定的安全组 ID 列表。
        :type security_group_ids: List[str] (optional)

        :param node_type: 节点规格，例如 `rabbitmq.c4.c2m4`。
        :type node_type: str (optional)

        :param number_of_broker_nodes: 集群节点总数。
        :type number_of_broker_nodes: int (optional)

        :param deploy_set_enabled: 是否启用部署集。
        :type deploy_set_enabled: bool (optional)

        :param storage_type: 磁盘类型，例如 `ssd`。
        :type storage_type: str (optional)

        :param storage_size: 每个节点的单盘容量，单位为 GB。
        :type storage_size: int (optional)

        :param public_access_enabled: 是否已开启公网访问。
        :type public_access_enabled: bool (optional)

        :param authentication_modes: 集群支持的认证方式列表，例如 `[\"SASL_PLAIN\"]`。
        :type authentication_modes: List[str] (optional)

        :param encryption_in_transit: encryption_in_transit attribute
        :type encryption_in_transit: List[str] (optional)

        :param messaging_protocols: 消息协议列表，例如 `[\"AMQP_0_9_1\"]`。
        :type messaging_protocols: List[str] (optional)

        :param billing: billing attribute
        :type billing: BillingInfo (optional)

        :param admin_username: 管理员用户名。通过 OpenAPI 创建集群时，默认用户名为 `root`。响应中不返回管理员密码。
        :type admin_username: str (optional)
        """
        super().__init__()
        self.rabbitmq_version = rabbitmq_version
        self.vpc_id = vpc_id
        self.subnet_ids = subnet_ids
        self.zone_names = zone_names
        self.security_group_ids = security_group_ids
        self.node_type = node_type
        self.number_of_broker_nodes = number_of_broker_nodes
        self.deploy_set_enabled = deploy_set_enabled
        self.storage_type = storage_type
        self.storage_size = storage_size
        self.public_access_enabled = public_access_enabled
        self.authentication_modes = authentication_modes
        self.encryption_in_transit = encryption_in_transit
        self.messaging_protocols = messaging_protocols
        self.billing = billing
        self.admin_username = admin_username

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
        if self.rabbitmq_version is not None:
            result['rabbitmqVersion'] = self.rabbitmq_version
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        if self.subnet_ids is not None:
            result['subnetIds'] = self.subnet_ids
        if self.zone_names is not None:
            result['zoneNames'] = self.zone_names
        if self.security_group_ids is not None:
            result['securityGroupIds'] = self.security_group_ids
        if self.node_type is not None:
            result['nodeType'] = self.node_type
        if self.number_of_broker_nodes is not None:
            result['numberOfBrokerNodes'] = self.number_of_broker_nodes
        if self.deploy_set_enabled is not None:
            result['deploySetEnabled'] = self.deploy_set_enabled
        if self.storage_type is not None:
            result['storageType'] = self.storage_type
        if self.storage_size is not None:
            result['storageSize'] = self.storage_size
        if self.public_access_enabled is not None:
            result['publicAccessEnabled'] = self.public_access_enabled
        if self.authentication_modes is not None:
            result['authenticationModes'] = self.authentication_modes
        if self.encryption_in_transit is not None:
            result['encryptionInTransit'] = self.encryption_in_transit
        if self.messaging_protocols is not None:
            result['messagingProtocols'] = self.messaging_protocols
        if self.billing is not None:
            result['billing'] = self.billing.to_dict()
        if self.admin_username is not None:
            result['adminUsername'] = self.admin_username
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ProvisionedInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('rabbitmqVersion') is not None:
            self.rabbitmq_version = m.get('rabbitmqVersion')
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        if m.get('subnetIds') is not None:
            self.subnet_ids = m.get('subnetIds')
        if m.get('zoneNames') is not None:
            self.zone_names = m.get('zoneNames')
        if m.get('securityGroupIds') is not None:
            self.security_group_ids = m.get('securityGroupIds')
        if m.get('nodeType') is not None:
            self.node_type = m.get('nodeType')
        if m.get('numberOfBrokerNodes') is not None:
            self.number_of_broker_nodes = m.get('numberOfBrokerNodes')
        if m.get('deploySetEnabled') is not None:
            self.deploy_set_enabled = m.get('deploySetEnabled')
        if m.get('storageType') is not None:
            self.storage_type = m.get('storageType')
        if m.get('storageSize') is not None:
            self.storage_size = m.get('storageSize')
        if m.get('publicAccessEnabled') is not None:
            self.public_access_enabled = m.get('publicAccessEnabled')
        if m.get('authenticationModes') is not None:
            self.authentication_modes = m.get('authenticationModes')
        if m.get('encryptionInTransit') is not None:
            self.encryption_in_transit = m.get('encryptionInTransit')
        if m.get('messagingProtocols') is not None:
            self.messaging_protocols = m.get('messagingProtocols')
        if m.get('billing') is not None:
            self.billing = BillingInfo().from_dict(m.get('billing'))
        if m.get('adminUsername') is not None:
            self.admin_username = m.get('adminUsername')
        return self
