"""
Request entity for CheckContainerNetworkCIDRRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CheckContainerNetworkCIDRRequest(AbstractModel):
    """
    Request entity for CheckContainerNetworkCIDRRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        max_pods_per_node,
        vpc_id,
        ip_version=None,
        cluster_ipcidr=None,
        cluster_ipcidripv6=None,
        container_cidr=None,
        container_cidripv6=None,
        vpc_cidr=None,
        vpc_cidripv6=None,
    ):
        """
        Initialize CheckContainerNetworkCIDRRequest request entity.

        :param ip_version: 容器网络 IP 地址版本，默认值为 `ipv4`，可选值为 `ipv4`、`ipv6`、`dualStack`。
        :type ip_version: str (optional)

        :param cluster_ipcidr: Cluster IPv4 网段。IP 版本为 IPv4 时必填。
        :type cluster_ipcidr: str (optional)

        :param cluster_ipcidripv6: Cluster IPv6 网段。IP 版本为 IPv6 时必填。
        :type cluster_ipcidripv6: str (optional)

        :param container_cidr: 容器网络 IPv4 网段。IP 版本为 IPv4 时必填。
        :type container_cidr: str (optional)

        :param container_cidripv6: 容器网络 IPv6 网段。IP 版本为 IPv6 时必填。
        :type container_cidripv6: str (optional)

        :param max_pods_per_node: 单节点最大容器组数量。
        :type max_pods_per_node: int (required)

        :param vpc_id: VPC ID。
        :type vpc_id: str (required)

        :param vpc_cidr: VPC IPv4 网段。IP 版本为 IPv4 时必填。
        :type vpc_cidr: str (optional)

        :param vpc_cidripv6: VPC IPv6 网段。IP 版本为 IPv6 时必填。
        :type vpc_cidripv6: str (optional)
        """
        super().__init__()
        self.ip_version = ip_version
        self.cluster_ipcidr = cluster_ipcidr
        self.cluster_ipcidripv6 = cluster_ipcidripv6
        self.container_cidr = container_cidr
        self.container_cidripv6 = container_cidripv6
        self.max_pods_per_node = max_pods_per_node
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
        if self.ip_version is not None:
            result['ipVersion'] = self.ip_version
        if self.cluster_ipcidr is not None:
            result['clusterIPCIDR'] = self.cluster_ipcidr
        if self.cluster_ipcidripv6 is not None:
            result['clusterIPCIDRIPv6'] = self.cluster_ipcidripv6
        if self.container_cidr is not None:
            result['containerCIDR'] = self.container_cidr
        if self.container_cidripv6 is not None:
            result['containerCIDRIPv6'] = self.container_cidripv6
        if self.max_pods_per_node is not None:
            result['maxPodsPerNode'] = self.max_pods_per_node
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
        :rtype: CheckContainerNetworkCIDRRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('ipVersion') is not None:
            self.ip_version = m.get('ipVersion')
        if m.get('clusterIPCIDR') is not None:
            self.cluster_ipcidr = m.get('clusterIPCIDR')
        if m.get('clusterIPCIDRIPv6') is not None:
            self.cluster_ipcidripv6 = m.get('clusterIPCIDRIPv6')
        if m.get('containerCIDR') is not None:
            self.container_cidr = m.get('containerCIDR')
        if m.get('containerCIDRIPv6') is not None:
            self.container_cidripv6 = m.get('containerCIDRIPv6')
        if m.get('maxPodsPerNode') is not None:
            self.max_pods_per_node = m.get('maxPodsPerNode')
        if m.get('vpcID') is not None:
            self.vpc_id = m.get('vpcID')
        if m.get('vpcCIDR') is not None:
            self.vpc_cidr = m.get('vpcCIDR')
        if m.get('vpcCIDRIPv6') is not None:
            self.vpc_cidripv6 = m.get('vpcCIDRIPv6')
        return self
