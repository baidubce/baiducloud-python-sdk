"""
Request entity for CheckAuxiliaryIPCIDRRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CheckAuxiliaryIPCIDRRequest(AbstractModel):
    """
    Request entity for CheckAuxiliaryIPCIDRRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        ip_version,
        vpc_id,
        is_ebpf,
        container_cidr=None,
        container_cidripv6=None,
        vpc_cidr=None,
        vpc_cidripv6=None,
    ):
        """
        Initialize CheckAuxiliaryIPCIDRRequest request entity.

        :param ip_version: 容器网络 IP 地址版本，可选值为 `ipv4`、`ipv6`、`dualStack`。
        :type ip_version: str (required)

        :param container_cidr: Container IPv4 网段。IP 版本为 IPv4 时必填。
        :type container_cidr: str (optional)

        :param container_cidripv6: Container IPv6 网段。IP 版本为 IPv6 时必填。
        :type container_cidripv6: str (optional)

        :param vpc_id: VPC ID。
        :type vpc_id: str (required)

        :param vpc_cidr: VPC IPv4 网段。IP 版本为 IPv4 时必填。
        :type vpc_cidr: str (optional)

        :param vpc_cidripv6: VPC IPv6 网段。IP 版本为 IPv6 时必填。
        :type vpc_cidripv6: str (optional)

        :param is_ebpf: 集群是否启用了 DataPath V2。
        :type is_ebpf: bool (required)
        """
        super().__init__()
        self.ip_version = ip_version
        self.container_cidr = container_cidr
        self.container_cidripv6 = container_cidripv6
        self.vpc_id = vpc_id
        self.vpc_cidr = vpc_cidr
        self.vpc_cidripv6 = vpc_cidripv6
        self.is_ebpf = is_ebpf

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
        if self.container_cidr is not None:
            result['containerCIDR'] = self.container_cidr
        if self.container_cidripv6 is not None:
            result['containerCIDRIPv6'] = self.container_cidripv6
        if self.vpc_id is not None:
            result['vpcID'] = self.vpc_id
        if self.vpc_cidr is not None:
            result['vpcCIDR'] = self.vpc_cidr
        if self.vpc_cidripv6 is not None:
            result['vpcCIDRIPv6'] = self.vpc_cidripv6
        if self.is_ebpf is not None:
            result['isEBPF'] = self.is_ebpf
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CheckAuxiliaryIPCIDRRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('ipVersion') is not None:
            self.ip_version = m.get('ipVersion')
        if m.get('containerCIDR') is not None:
            self.container_cidr = m.get('containerCIDR')
        if m.get('containerCIDRIPv6') is not None:
            self.container_cidripv6 = m.get('containerCIDRIPv6')
        if m.get('vpcID') is not None:
            self.vpc_id = m.get('vpcID')
        if m.get('vpcCIDR') is not None:
            self.vpc_cidr = m.get('vpcCIDR')
        if m.get('vpcCIDRIPv6') is not None:
            self.vpc_cidripv6 = m.get('vpcCIDRIPv6')
        if m.get('isEBPF') is not None:
            self.is_ebpf = m.get('isEBPF')
        return self
