"""
ContainerNetworkConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ContainerNetworkConfig(AbstractModel):
    """
    ContainerNetworkConfig
    """

    def __init__(
        self,
        mode=None,
        ip_version=None,
        lb_service_vpc_subnet_id=None,
        node_port_range_min=None,
        node_port_range_max=None,
        cluster_pod_cidr=None,
        cluster_ip_service_cidr=None,
        max_pods_per_node=None,
        kube_proxy_mode=None,
    ):
        """
        Initialize ContainerNetworkConfig instance.

        :param mode:
        :type mode: str (optional)

        :param ip_version:
        :type ip_version: str (optional)

        :param lb_service_vpc_subnet_id:
        :type lb_service_vpc_subnet_id: str (optional)

        :param node_port_range_min:
        :type node_port_range_min: int (optional)

        :param node_port_range_max:
        :type node_port_range_max: int (optional)

        :param cluster_pod_cidr:
        :type cluster_pod_cidr: str (optional)

        :param cluster_ip_service_cidr:
        :type cluster_ip_service_cidr: str (optional)

        :param max_pods_per_node:
        :type max_pods_per_node: int (optional)

        :param kube_proxy_mode:
        :type kube_proxy_mode: str (optional)
        """
        super().__init__()
        self.mode = mode
        self.ip_version = ip_version
        self.lb_service_vpc_subnet_id = lb_service_vpc_subnet_id
        self.node_port_range_min = node_port_range_min
        self.node_port_range_max = node_port_range_max
        self.cluster_pod_cidr = cluster_pod_cidr
        self.cluster_ip_service_cidr = cluster_ip_service_cidr
        self.max_pods_per_node = max_pods_per_node
        self.kube_proxy_mode = kube_proxy_mode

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
        if self.mode is not None:
            result['mode'] = self.mode
        if self.ip_version is not None:
            result['ipVersion'] = self.ip_version
        if self.lb_service_vpc_subnet_id is not None:
            result['lbServiceVPCSubnetID'] = self.lb_service_vpc_subnet_id
        if self.node_port_range_min is not None:
            result['nodePortRangeMin'] = self.node_port_range_min
        if self.node_port_range_max is not None:
            result['nodePortRangeMax'] = self.node_port_range_max
        if self.cluster_pod_cidr is not None:
            result['clusterPodCIDR'] = self.cluster_pod_cidr
        if self.cluster_ip_service_cidr is not None:
            result['clusterIPServiceCIDR'] = self.cluster_ip_service_cidr
        if self.max_pods_per_node is not None:
            result['maxPodsPerNode'] = self.max_pods_per_node
        if self.kube_proxy_mode is not None:
            result['kubeProxyMode'] = self.kube_proxy_mode
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ContainerNetworkConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('ipVersion') is not None:
            self.ip_version = m.get('ipVersion')
        if m.get('lbServiceVPCSubnetID') is not None:
            self.lb_service_vpc_subnet_id = m.get('lbServiceVPCSubnetID')
        if m.get('nodePortRangeMin') is not None:
            self.node_port_range_min = m.get('nodePortRangeMin')
        if m.get('nodePortRangeMax') is not None:
            self.node_port_range_max = m.get('nodePortRangeMax')
        if m.get('clusterPodCIDR') is not None:
            self.cluster_pod_cidr = m.get('clusterPodCIDR')
        if m.get('clusterIPServiceCIDR') is not None:
            self.cluster_ip_service_cidr = m.get('clusterIPServiceCIDR')
        if m.get('maxPodsPerNode') is not None:
            self.max_pods_per_node = m.get('maxPodsPerNode')
        if m.get('kubeProxyMode') is not None:
            self.kube_proxy_mode = m.get('kubeProxyMode')
        return self
