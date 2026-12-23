"""
Provisioned information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_rabbitmq.models.billing import Billing


class Provisioned(AbstractModel):
    """
    Provisioned
    """

    def __init__(
        self,
        rabbitmq_version=None,
        vpc_id=None,
        subnet_ids=None,
        security_group_ids=None,
        node_type=None,
        number_of_broker_nodes=None,
        deploy_set_enabled=None,
        storage_type=None,
        storage_size=None,
        public_access_enabled=None,
        encryption_in_transit=None,
        admin_password=None,
        billing=None,
    ):
        """
        Initialize Provisioned instance.

        :param rabbitmq_version: rabbitmq_version attribute
        :type rabbitmq_version: str (optional)

        :param vpc_id: 必填。集群所在的虚拟私有云（VPC）ID，可在 VPC 控制台查询。
        :type vpc_id: str (optional)

        :param subnet_ids: subnet_ids attribute
        :type subnet_ids: List[str] (optional)

        :param security_group_ids: security_group_ids attribute
        :type security_group_ids: List[str] (optional)

        :param node_type: 必填。节点规格名称，例如 `rabbitmq.c4.c2m4`。请选择目标地域有库存且当前账号有配额的规格。
        :type node_type: str (optional)

        :param number_of_broker_nodes: 必填。集群节点总数，须为正奇数且不少于所选子网数。可选范围以目标地域为准。
        :type number_of_broker_nodes: int (optional)

        :param deploy_set_enabled: 可选。是否启用部署集，默认值为 `true`。
        :type deploy_set_enabled: bool (optional)

        :param storage_type: storage_type attribute
        :type storage_type: str (optional)

        :param storage_size: 必填。每个节点的磁盘容量，单位为 GB，取值范围为 100～32000。每个节点使用 1 块磁盘。
        :type storage_size: int (optional)

        :param public_access_enabled: 可选。是否开启公网访问，默认值为 `false`。开启时系统自动分配弹性公网 IP（EIP）并设置带宽。
        :type public_access_enabled: bool (optional)

        :param encryption_in_transit: encryption_in_transit attribute
        :type encryption_in_transit: List[str] (optional)

        :param admin_password: admin_password attribute
        :type admin_password: str (optional)

        :param billing: billing attribute
        :type billing: Billing (optional)
        """
        super().__init__()
        self.rabbitmq_version = rabbitmq_version
        self.vpc_id = vpc_id
        self.subnet_ids = subnet_ids
        self.security_group_ids = security_group_ids
        self.node_type = node_type
        self.number_of_broker_nodes = number_of_broker_nodes
        self.deploy_set_enabled = deploy_set_enabled
        self.storage_type = storage_type
        self.storage_size = storage_size
        self.public_access_enabled = public_access_enabled
        self.encryption_in_transit = encryption_in_transit
        self.admin_password = admin_password
        self.billing = billing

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
        if self.encryption_in_transit is not None:
            result['encryptionInTransit'] = self.encryption_in_transit
        if self.admin_password is not None:
            result['adminPassword'] = self.admin_password
        if self.billing is not None:
            result['billing'] = self.billing.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Provisioned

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
        if m.get('encryptionInTransit') is not None:
            self.encryption_in_transit = m.get('encryptionInTransit')
        if m.get('adminPassword') is not None:
            self.admin_password = m.get('adminPassword')
        if m.get('billing') is not None:
            self.billing = Billing().from_dict(m.get('billing'))
        return self
