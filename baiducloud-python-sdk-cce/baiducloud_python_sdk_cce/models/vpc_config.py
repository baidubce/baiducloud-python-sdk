"""
VPCConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.security_group import SecurityGroup


class VPCConfig(AbstractModel):
    """
    VPCConfig
    """

    def __init__(
        self,
        vpc_id=None,
        vpc_subnet_id=None,
        security_group_id=None,
        security_group_type=None,
        security_group=None,
        vpc_subnet_type=None,
        vpc_subnet_cidr=None,
        vpc_subnet_cidripv6=None,
        available_zone=None,
        optional_subnet_ids=None,
    ):
        """
        Initialize VPCConfig instance.

        :param vpc_id: VPC ID. 为空时使用集群的VPC ID
        :type vpc_id: str (optional)

        :param vpc_subnet_id: VPC 子网 ID. 新建节点必须设置此值. 已有节点无需设置.
        :type vpc_subnet_id: str (optional)

        :param security_group_id: 安全组 ID. 新建节点如果没有设置 securityGroup 必须设置此值. 已有节点无需设置.
        :type security_group_id: str (optional)

        :param security_group_type: 安全组类型，可选[normal，enterprise]，默认为 normal
        :type security_group_type: str (optional)

        :param security_group: security_group attribute
        :type security_group: SecurityGroup (optional)

        :param vpc_subnet_type: VPC 子网类型，可选 [ BBC, BCC ]. 创建集群时无需设置，后台根据子网ID自动设置.
        :type vpc_subnet_type: str (optional)

        :param vpc_subnet_cidr: VPC 子网网段. 创建集群时无需设置，后台根据子网ID自动设置.
        :type vpc_subnet_cidr: str (optional)

        :param vpc_subnet_cidripv6: VPC IPv6 子网网段. 创建集群时无需设置，后台根据子网ID自动设置.
        :type vpc_subnet_cidripv6: str (optional)

        :param available_zone: available_zone attribute
        :type available_zone: str (optional)

        :param optional_subnet_ids: 可选子网 ID 列表，支持多子网创建节点.
        :type optional_subnet_ids: List[str] (optional)
        """
        super().__init__()
        self.vpc_id = vpc_id
        self.vpc_subnet_id = vpc_subnet_id
        self.security_group_id = security_group_id
        self.security_group_type = security_group_type
        self.security_group = security_group
        self.vpc_subnet_type = vpc_subnet_type
        self.vpc_subnet_cidr = vpc_subnet_cidr
        self.vpc_subnet_cidripv6 = vpc_subnet_cidripv6
        self.available_zone = available_zone
        self.optional_subnet_ids = optional_subnet_ids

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
        if self.vpc_id is not None:
            result['vpcID'] = self.vpc_id
        if self.vpc_subnet_id is not None:
            result['vpcSubnetID'] = self.vpc_subnet_id
        if self.security_group_id is not None:
            result['securityGroupID'] = self.security_group_id
        if self.security_group_type is not None:
            result['securityGroupType'] = self.security_group_type
        if self.security_group is not None:
            result['securityGroup'] = self.security_group.to_dict()
        if self.vpc_subnet_type is not None:
            result['vpcSubnetType'] = self.vpc_subnet_type
        if self.vpc_subnet_cidr is not None:
            result['vpcSubnetCIDR'] = self.vpc_subnet_cidr
        if self.vpc_subnet_cidripv6 is not None:
            result['vpcSubnetCIDRIPv6'] = self.vpc_subnet_cidripv6
        if self.available_zone is not None:
            result['availableZone'] = self.available_zone
        if self.optional_subnet_ids is not None:
            result['optionalSubnetIDs'] = self.optional_subnet_ids
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: VPCConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('vpcID') is not None:
            self.vpc_id = m.get('vpcID')
        if m.get('vpcSubnetID') is not None:
            self.vpc_subnet_id = m.get('vpcSubnetID')
        if m.get('securityGroupID') is not None:
            self.security_group_id = m.get('securityGroupID')
        if m.get('securityGroupType') is not None:
            self.security_group_type = m.get('securityGroupType')
        if m.get('securityGroup') is not None:
            self.security_group = SecurityGroup().from_dict(m.get('securityGroup'))
        if m.get('vpcSubnetType') is not None:
            self.vpc_subnet_type = m.get('vpcSubnetType')
        if m.get('vpcSubnetCIDR') is not None:
            self.vpc_subnet_cidr = m.get('vpcSubnetCIDR')
        if m.get('vpcSubnetCIDRIPv6') is not None:
            self.vpc_subnet_cidripv6 = m.get('vpcSubnetCIDRIPv6')
        if m.get('availableZone') is not None:
            self.available_zone = m.get('availableZone')
        if m.get('optionalSubnetIDs') is not None:
            self.optional_subnet_ids = m.get('optionalSubnetIDs')
        return self
