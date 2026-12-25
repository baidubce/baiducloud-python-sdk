"""
Request entity for RecommendContainerCIDRRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class RecommendContainerCIDRRequest(AbstractModel):
    """
    Request entity for RecommendContainerCIDRRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        cluster_max_node_num,
        k8s_version,
        max_pods_per_node,
        vpc_id,
        ip_version=None,
        private_net_cidrs=None,
        private_net_cidripv6s=None,
        vpc_cidr=None,
        vpc_cidripv6=None,
    ):
        """
        Initialize RecommendContainerCIDRRequest request entity.

        :param cluster_max_node_num: 集群最大节点数。
        :type cluster_max_node_num: int (required)

        :param ip_version: 容器网络 IP 地址版本，默认值为 `ipv4`，可选值为 `ipv4`、`ipv6`、`dualStack`。
        :type ip_version: str (optional)

        :param k8s_version: 集群的 Kubernetes 版本。
        :type k8s_version: str (required)

        :param max_pods_per_node: 单节点最大容器组数量。
        :type max_pods_per_node: int (required)

        :param private_net_cidrs: private_net_cidrs parameter
        :type private_net_cidrs: List[str] (optional)

        :param private_net_cidripv6s: 字符串列表，元素类型为 String。IPv6 私有网络地址段，目前仅支持 `fc00::/7`。
        :type private_net_cidripv6s: List[str] (optional)

        :param vpc_id: VPC ID。
        :type vpc_id: str (required)

        :param vpc_cidr: VPC IPv4 网段。IP 版本为 IPv4 时必填。
        :type vpc_cidr: str (optional)

        :param vpc_cidripv6: VPC IPv6 网段。IP 版本为 IPv6 时必填。
        :type vpc_cidripv6: str (optional)
        """
        super().__init__()
        self.cluster_max_node_num = cluster_max_node_num
        self.ip_version = ip_version
        self.k8s_version = k8s_version
        self.max_pods_per_node = max_pods_per_node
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
        if self.cluster_max_node_num is not None:
            result['clusterMaxNodeNum'] = self.cluster_max_node_num
        if self.ip_version is not None:
            result['ipVersion'] = self.ip_version
        if self.k8s_version is not None:
            result['k8sVersion'] = self.k8s_version
        if self.max_pods_per_node is not None:
            result['maxPodsPerNode'] = self.max_pods_per_node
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
        :rtype: RecommendContainerCIDRRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterMaxNodeNum') is not None:
            self.cluster_max_node_num = m.get('clusterMaxNodeNum')
        if m.get('ipVersion') is not None:
            self.ip_version = m.get('ipVersion')
        if m.get('k8sVersion') is not None:
            self.k8s_version = m.get('k8sVersion')
        if m.get('maxPodsPerNode') is not None:
            self.max_pods_per_node = m.get('maxPodsPerNode')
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
