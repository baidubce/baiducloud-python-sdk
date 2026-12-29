"""
ClusterSpec information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.master_config import MasterConfig

from baiducloud_python_sdk_cce.models.container_network_config import ContainerNetworkConfig

from baiducloud_python_sdk_cce.models.k8_s_custom_config import K8SCustomConfig

from baiducloud_python_sdk_cce.models.tag import Tag


class ClusterSpec(AbstractModel):
    """
    ClusterSpec
    """

    def __init__(
        self,
        cluster_id=None,
        cluster_name=None,
        cluster_type=None,
        description=None,
        k8s_version=None,
        runtime_type=None,
        runtime_version=None,
        vpc_id=None,
        vpc_cidr=None,
        vpc_cidripv6=None,
        plugins=None,
        master_config=None,
        container_network_config=None,
        k8s_custom_config=None,
        plugins_config=None,
        forbid_delete=None,
        resource_charging_option=None,
        authenticate_mode=None,
        tags=None,
    ):
        """
        Initialize ClusterSpec instance.

        :param cluster_id: 集群ID. 创建集群时不需要传递此字段
        :type cluster_id: str (optional)

        :param cluster_name: 集群名称. 集群名称只能包含英文大小写字母、数字、-、.、和_ 名称长度不超过65个字符，不可为空
        :type cluster_name: str (optional)

        :param cluster_type: 集群类型，目前仅支持 normal. 默认值 normal
        :type cluster_type: str (optional)

        :param description: 集群描述
        :type description: str (optional)

        :param k8s_version: k8s_version attribute
        :type k8s_version: str (optional)

        :param runtime_type: runtime_type attribute
        :type runtime_type: str (optional)

        :param runtime_version: 容器运行时的版本，目前仅支持18.9.2. 默认值18.9.2
        :type runtime_version: str (optional)

        :param vpc_id: VPC ID
        :type vpc_id: str (optional)

        :param vpc_cidr: VPC 网段 创建集群时无需设置此值
        :type vpc_cidr: str (optional)

        :param vpc_cidripv6: VPC IPv6 网段 创建集群时无需设置此值
        :type vpc_cidripv6: str (optional)

        :param plugins: plugins attribute
        :type plugins: List[str] (optional)

        :param master_config: master_config attribute
        :type master_config: MasterConfig (optional)

        :param container_network_config: container_network_config attribute
        :type container_network_config: ContainerNetworkConfig (optional)

        :param k8s_custom_config: k8s_custom_config attribute
        :type k8s_custom_config: K8SCustomConfig (optional)

        :param plugins_config: 插件 Helm 安装配置
        :type plugins_config: str (optional)

        :param forbid_delete: 集群删除保护标识，true 表示开启删除保护不允许删除集群；false 表示关闭删除保护允许删除集群
        :type forbid_delete: bool (optional)

        :param resource_charging_option: resource_charging_option attribute
        :type resource_charging_option: object (optional)

        :param authenticate_mode: APIServer 认证模式，可选x509、oidc
        :type authenticate_mode: str (optional)

        :param tags: 标签
        :type tags: List[Tag] (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.cluster_name = cluster_name
        self.cluster_type = cluster_type
        self.description = description
        self.k8s_version = k8s_version
        self.runtime_type = runtime_type
        self.runtime_version = runtime_version
        self.vpc_id = vpc_id
        self.vpc_cidr = vpc_cidr
        self.vpc_cidripv6 = vpc_cidripv6
        self.plugins = plugins
        self.master_config = master_config
        self.container_network_config = container_network_config
        self.k8s_custom_config = k8s_custom_config
        self.plugins_config = plugins_config
        self.forbid_delete = forbid_delete
        self.resource_charging_option = resource_charging_option
        self.authenticate_mode = authenticate_mode
        self.tags = tags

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
            result['clusterID'] = self.cluster_id
        if self.cluster_name is not None:
            result['clusterName'] = self.cluster_name
        if self.cluster_type is not None:
            result['clusterType'] = self.cluster_type
        if self.description is not None:
            result['description'] = self.description
        if self.k8s_version is not None:
            result['k8sVersion'] = self.k8s_version
        if self.runtime_type is not None:
            result['runtimeType'] = self.runtime_type
        if self.runtime_version is not None:
            result['runtimeVersion'] = self.runtime_version
        if self.vpc_id is not None:
            result['vpcID'] = self.vpc_id
        if self.vpc_cidr is not None:
            result['vpcCIDR'] = self.vpc_cidr
        if self.vpc_cidripv6 is not None:
            result['vpcCIDRIPv6'] = self.vpc_cidripv6
        if self.plugins is not None:
            result['plugins'] = self.plugins
        if self.master_config is not None:
            result['masterConfig'] = self.master_config.to_dict()
        if self.container_network_config is not None:
            result['containerNetworkConfig'] = self.container_network_config.to_dict()
        if self.k8s_custom_config is not None:
            result['k8sCustomConfig'] = self.k8s_custom_config.to_dict()
        if self.plugins_config is not None:
            result['PluginsConfig'] = self.plugins_config
        if self.forbid_delete is not None:
            result['ForbidDelete'] = self.forbid_delete
        if self.resource_charging_option is not None:
            result['ResourceChargingOption'] = self.resource_charging_option
        if self.authenticate_mode is not None:
            result['AuthenticateMode'] = self.authenticate_mode
        if self.tags is not None:
            result['Tags'] = [i.to_dict() for i in self.tags]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ClusterSpec

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('clusterName') is not None:
            self.cluster_name = m.get('clusterName')
        if m.get('clusterType') is not None:
            self.cluster_type = m.get('clusterType')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('k8sVersion') is not None:
            self.k8s_version = m.get('k8sVersion')
        if m.get('runtimeType') is not None:
            self.runtime_type = m.get('runtimeType')
        if m.get('runtimeVersion') is not None:
            self.runtime_version = m.get('runtimeVersion')
        if m.get('vpcID') is not None:
            self.vpc_id = m.get('vpcID')
        if m.get('vpcCIDR') is not None:
            self.vpc_cidr = m.get('vpcCIDR')
        if m.get('vpcCIDRIPv6') is not None:
            self.vpc_cidripv6 = m.get('vpcCIDRIPv6')
        if m.get('plugins') is not None:
            self.plugins = m.get('plugins')
        if m.get('masterConfig') is not None:
            self.master_config = MasterConfig().from_dict(m.get('masterConfig'))
        if m.get('containerNetworkConfig') is not None:
            self.container_network_config = ContainerNetworkConfig().from_dict(m.get('containerNetworkConfig'))
        if m.get('k8sCustomConfig') is not None:
            self.k8s_custom_config = K8SCustomConfig().from_dict(m.get('k8sCustomConfig'))
        if m.get('PluginsConfig') is not None:
            self.plugins_config = m.get('PluginsConfig')
        if m.get('ForbidDelete') is not None:
            self.forbid_delete = m.get('ForbidDelete')
        if m.get('ResourceChargingOption') is not None:
            self.resource_charging_option = m.get('ResourceChargingOption')
        if m.get('AuthenticateMode') is not None:
            self.authenticate_mode = m.get('AuthenticateMode')
        if m.get('Tags') is not None:
            self.tags = [Tag().from_dict(i) for i in m.get('Tags')]
        return self
