"""
Request entity for RecommendClusterIPCIDRRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class RecommendClusterIPCIDRRequest(AbstractModel):
    """
    Request entity for RecommendClusterIPCIDRRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        cluster_max_service_num,
        vpc_id,
        ip_version=None,
        container_cidr=None,
        container_cidripv6=None,
        private_net_cidrs=None,
        private_net_cidripv6s=None,
        vpc_cidr=None,
        vpc_cidripv6=None,
    ):
        """
        Initialize RecommendClusterIPCIDRRequest request entity.

        :param cluster_max_service_num: 集群最大 Service 数量。
        :type cluster_max_service_num: int (required)

        :param ip_version: 容器网络 IP 地址版本，默认值为 `ipv4`，可选值为 `ipv4`、`ipv6`、`dualStack`。
        :type ip_version: str (optional)

        :param container_cidr: 容器网络 IPv4 网段。IP 版本为 IPv4 时必填。
        :type container_cidr: str (optional)

        :param container_cidripv6: 容器网络 IPv6 网段。IP 版本为 IPv6 时必填。
        :type container_cidripv6: str (optional)

        :param private_net_cidrs: private_net_cidrs parameter
        :type private_net_cidrs: List[str] (optional)

        :param private_net_cidripv6s: 字符串列表，元素类型为 String。IPv6 私有网络地址段，目前仅支持 `fc00::/7`。
        :type private_net_cidripv6s: List[str] (optional)

        :param vpc_id: VPC ID。用于查询 VPC 辅助网段，推荐时排除与辅助网段冲突的网段。
        :type vpc_id: str (required)

        :param vpc_cidr: VPC IPv4 网段。IP 版本为 IPv4 时必填。
        :type vpc_cidr: str (optional)

        :param vpc_cidripv6: VPC IPv6 网段。IP 版本为 IPv6 时必填。
        :type vpc_cidripv6: str (optional)
        """
        super().__init__()
        self.cluster_max_service_num = cluster_max_service_num
        self.ip_version = ip_version
        self.container_cidr = container_cidr
        self.container_cidripv6 = container_cidripv6
        self.private_net_cidrs = private_net_cidrs
        self.private_net_cidripv6s = private_net_cidripv6s
        self.vpc_id = vpc_id
        self.vpc_cidr = vpc_cidr
        self.vpc_cidripv6 = vpc_cidripv6

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.cluster_max_service_num is not None:
            result['clusterMaxServiceNum'] = self.cluster_max_service_num
        if self.ip_version is not None:
            result['ipVersion'] = self.ip_version
        if self.container_cidr is not None:
            result['containerCIDR'] = self.container_cidr
        if self.container_cidripv6 is not None:
            result['containerCIDRIPv6'] = self.container_cidripv6
        if self.private_net_cidrs is not None:
            result['privateNetCIDRs'] = self.private_net_cidrs
        if self.private_net_cidripv6s is not None:
            result['privateNetCIDRIPv6s'] = self.private_net_cidripv6s
        if self.vpc_id is not None:
            result['vpcID'] = self.vpc_id
        if self.vpc_cidr is not None:
            result['vpcCIDR'] = self.vpc_cidr
        if self.vpc_cidripv6 is not None:
            result['vpcCIDRIPv6'] = self.vpc_cidripv6
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RecommendClusterIPCIDRRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterMaxServiceNum') is not None:
            self.cluster_max_service_num = m.get('clusterMaxServiceNum')
        if m.get('ipVersion') is not None:
            self.ip_version = m.get('ipVersion')
        if m.get('containerCIDR') is not None:
            self.container_cidr = m.get('containerCIDR')
        if m.get('containerCIDRIPv6') is not None:
            self.container_cidripv6 = m.get('containerCIDRIPv6')
        if m.get('privateNetCIDRs') is not None:
            self.private_net_cidrs = m.get('privateNetCIDRs')
        if m.get('privateNetCIDRIPv6s') is not None:
            self.private_net_cidripv6s = m.get('privateNetCIDRIPv6s')
        if m.get('vpcID') is not None:
            self.vpc_id = m.get('vpcID')
        if m.get('vpcCIDR') is not None:
            self.vpc_cidr = m.get('vpcCIDR')
        if m.get('vpcCIDRIPv6') is not None:
            self.vpc_cidripv6 = m.get('vpcCIDRIPv6')
        return self
