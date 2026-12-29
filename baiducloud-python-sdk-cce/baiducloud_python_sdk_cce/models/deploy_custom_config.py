"""
DeployCustomConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.docker_config import DockerConfig

from baiducloud_python_sdk_cce.models.containerd_config import ContainerdConfig

from baiducloud_python_sdk_cce.models.kata_config import KataConfig


class DeployCustomConfig(AbstractModel):
    """
    DeployCustomConfig
    """

    def __init__(
        self,
        docker_config=None,
        containerd_config=None,
        kubelet_root_dir=None,
        registry_pull_qps=None,
        registry_burst=None,
        pod_pids_limit=None,
        event_record_qps=None,
        event_burst=None,
        kube_apiqps=None,
        kube_api_burst=None,
        max_pods=None,
        cpu_manager_policy=None,
        topology_manager_scope=None,
        topology_manager_policy=None,
        cpu_cfs_quota=None,
        post_user_script_failed_auto_cordon=None,
        kubelet_bind_address_type=None,
        enable_resource_reserved=None,
        kube_reserved=None,
        enable_cordon=None,
        pre_user_script=None,
        post_user_script=None,
        kata_config=None,
        resolv_conf=None,
        allowed_unsafe_sysctls=None,
        serialize_image_pulls=None,
        eviction_hard=None,
        eviction_soft=None,
        eviction_soft_grace_period=None,
        container_log_max_files=None,
        container_log_max_size=None,
        feature_gates=None,
        read_only_port=None,
        cpu_cfs_quota_period=None,
    ):
        """
        Initialize DeployCustomConfig instance.

        :param docker_config: docker_config attribute
        :type docker_config: DockerConfig (optional)

        :param containerd_config: containerd_config attribute
        :type containerd_config: ContainerdConfig (optional)

        :param kubelet_root_dir: kubelet 数据目录
        :type kubelet_root_dir: str (optional)

        :param registry_pull_qps: 每秒钟可以执行的镜像仓库拉取操作限值。 此值必须为非负整数，将其设置为 0 表示没有限值
        :type registry_pull_qps: int (optional)

        :param registry_burst: registry_burst attribute
        :type registry_burst: int (optional)

        :param pod_pids_limit: 每个 Pod 中可使用的 PID 个数上限
        :type pod_pids_limit: int (optional)

        :param event_record_qps: 每秒钟可创建的事件个数上限。此值必须为非负整数，将其设置为 0 表示没有限值
        :type event_record_qps: int (optional)

        :param event_burst: event_burst attribute
        :type event_burst: int (optional)

        :param kube_apiqps: 与 Kubernetes API 服务器通信时的 QPS 限制（每秒查询数）
        :type kube_apiqps: int (optional)

        :param kube_api_burst: 与 Kubernetes API 服务器通信时突发的流量限制，此值必须为非负整数
        :type kube_api_burst: int (optional)

        :param max_pods: 节点 kubelet 上运行的 Pod 个数上限。此值必须为非负整数
        :type max_pods: int (optional)

        :param cpu_manager_policy: 要使用的cpuManagerPolicy策略名称，可选[none，static]，默认值为none
        :type cpu_manager_policy: str (optional)

        :param topology_manager_scope: 拓扑管理器作用域，可选[pod，container],默认值为container
        :type topology_manager_scope: str (optional)

        :param topology_manager_policy: topology_manager_policy attribute
        :type topology_manager_policy: str (optional)

        :param cpu_cfs_quota: 是否为设置了CPU限制的容器实施CPU CFS配额约束
        :type cpu_cfs_quota: bool (optional)

        :param post_user_script_failed_auto_cordon: 部署时执行脚本失败后是否自动封锁节点
        :type post_user_script_failed_auto_cordon: bool (optional)

        :param kubelet_bind_address_type: kubelet绑定地址类型，可选[all，local，hostip]，默认值为hostip
        :type kubelet_bind_address_type: str (optional)

        :param enable_resource_reserved: 是否开启资源预留
        :type enable_resource_reserved: bool (optional)

        :param kube_reserved: 资源预留配额，例如 { cpu: 100m, memory: 1000Mi }
        :type kube_reserved: Dict[str, str] (optional)

        :param enable_cordon: 是否封锁节点
        :type enable_cordon: bool (optional)

        :param pre_user_script: 部署前执行脚本, 前端 base64编码后传参
        :type pre_user_script: str (optional)

        :param post_user_script: 部署后执行脚本, 前端 base64编码后传参
        :type post_user_script: str (optional)

        :param kata_config: kata_config attribute
        :type kata_config: KataConfig (optional)

        :param resolv_conf: 容器内使用的 DNS 解析配置文件。默认值：/etc/resolv.conf
        :type resolv_conf: str (optional)

        :param allowed_unsafe_sysctls: 设置允许使用的非安全的 sysctl 或 sysctl 通配符
        :type allowed_unsafe_sysctls: str (optional)

        :param serialize_image_pulls: 串行拉取镜像。默认值：true
        :type serialize_image_pulls: bool (optional)

        :param eviction_hard: 硬性驱逐门限
        :type eviction_hard: Dict[str, str] (optional)

        :param eviction_soft: 软性驱逐阈值
        :type eviction_soft: Dict[str, str] (optional)

        :param eviction_soft_grace_period: 驱逐宽限期，需已设置 evictionSoft
        :type eviction_soft_grace_period: Dict[str, str] (optional)

        :param container_log_max_files: 容器的日志文件个数上限。此值必须大于等于 2，且容器运行时需为 containerd。默认值：5
        :type container_log_max_files: int (optional)

        :param container_log_max_size: 容器日志文件轮换生成新文件的最大阈值。容器运行时需为 containerd
        :type container_log_max_size: str (optional)

        :param feature_gates: 实验性特性的特性开关组
        :type feature_gates: Dict[str, bool] (optional)

        :param read_only_port: kubelet 无鉴权只读端口
        :type read_only_port: int (optional)

        :param cpu_cfs_quota_period: 设置 CPU CFS 配额周期值。默认值：100ms
        :type cpu_cfs_quota_period: int (optional)
        """
        super().__init__()
        self.docker_config = docker_config
        self.containerd_config = containerd_config
        self.kubelet_root_dir = kubelet_root_dir
        self.registry_pull_qps = registry_pull_qps
        self.registry_burst = registry_burst
        self.pod_pids_limit = pod_pids_limit
        self.event_record_qps = event_record_qps
        self.event_burst = event_burst
        self.kube_apiqps = kube_apiqps
        self.kube_api_burst = kube_api_burst
        self.max_pods = max_pods
        self.cpu_manager_policy = cpu_manager_policy
        self.topology_manager_scope = topology_manager_scope
        self.topology_manager_policy = topology_manager_policy
        self.cpu_cfs_quota = cpu_cfs_quota
        self.post_user_script_failed_auto_cordon = post_user_script_failed_auto_cordon
        self.kubelet_bind_address_type = kubelet_bind_address_type
        self.enable_resource_reserved = enable_resource_reserved
        self.kube_reserved = kube_reserved
        self.enable_cordon = enable_cordon
        self.pre_user_script = pre_user_script
        self.post_user_script = post_user_script
        self.kata_config = kata_config
        self.resolv_conf = resolv_conf
        self.allowed_unsafe_sysctls = allowed_unsafe_sysctls
        self.serialize_image_pulls = serialize_image_pulls
        self.eviction_hard = eviction_hard
        self.eviction_soft = eviction_soft
        self.eviction_soft_grace_period = eviction_soft_grace_period
        self.container_log_max_files = container_log_max_files
        self.container_log_max_size = container_log_max_size
        self.feature_gates = feature_gates
        self.read_only_port = read_only_port
        self.cpu_cfs_quota_period = cpu_cfs_quota_period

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
        if self.docker_config is not None:
            result['dockerConfig'] = self.docker_config.to_dict()
        if self.containerd_config is not None:
            result['containerdConfig'] = self.containerd_config.to_dict()
        if self.kubelet_root_dir is not None:
            result['kubeletRootDir'] = self.kubelet_root_dir
        if self.registry_pull_qps is not None:
            result['registryPullQPS'] = self.registry_pull_qps
        if self.registry_burst is not None:
            result['registryBurst'] = self.registry_burst
        if self.pod_pids_limit is not None:
            result['podPidsLimit'] = self.pod_pids_limit
        if self.event_record_qps is not None:
            result['eventRecordQPS'] = self.event_record_qps
        if self.event_burst is not None:
            result['eventBurst'] = self.event_burst
        if self.kube_apiqps is not None:
            result['kubeAPIQPS'] = self.kube_apiqps
        if self.kube_api_burst is not None:
            result['kubeAPIBurst'] = self.kube_api_burst
        if self.max_pods is not None:
            result['maxPods'] = self.max_pods
        if self.cpu_manager_policy is not None:
            result['cpuManagerPolicy'] = self.cpu_manager_policy
        if self.topology_manager_scope is not None:
            result['topologyManagerScope'] = self.topology_manager_scope
        if self.topology_manager_policy is not None:
            result['topologyManagerPolicy'] = self.topology_manager_policy
        if self.cpu_cfs_quota is not None:
            result['cpuCFSQuota'] = self.cpu_cfs_quota
        if self.post_user_script_failed_auto_cordon is not None:
            result['postUserScriptFailedAutoCordon'] = self.post_user_script_failed_auto_cordon
        if self.kubelet_bind_address_type is not None:
            result['kubeletBindAddressType'] = self.kubelet_bind_address_type
        if self.enable_resource_reserved is not None:
            result['EnableResourceReserved'] = self.enable_resource_reserved
        if self.kube_reserved is not None:
            result['kubeReserved'] = self.kube_reserved
        if self.enable_cordon is not None:
            result['enableCordon'] = self.enable_cordon
        if self.pre_user_script is not None:
            result['preUserScript'] = self.pre_user_script
        if self.post_user_script is not None:
            result['postUserScript'] = self.post_user_script
        if self.kata_config is not None:
            result['kataConfig'] = self.kata_config.to_dict()
        if self.resolv_conf is not None:
            result['resolvConf'] = self.resolv_conf
        if self.allowed_unsafe_sysctls is not None:
            result['allowedUnsafeSysctls'] = self.allowed_unsafe_sysctls
        if self.serialize_image_pulls is not None:
            result['serializeImagePulls'] = self.serialize_image_pulls
        if self.eviction_hard is not None:
            result['evictionHard'] = self.eviction_hard
        if self.eviction_soft is not None:
            result['evictionSoft'] = self.eviction_soft
        if self.eviction_soft_grace_period is not None:
            result['evictionSoftGracePeriod'] = self.eviction_soft_grace_period
        if self.container_log_max_files is not None:
            result['containerLogMaxFiles'] = self.container_log_max_files
        if self.container_log_max_size is not None:
            result['containerLogMaxSize'] = self.container_log_max_size
        if self.feature_gates is not None:
            result['featureGates'] = self.feature_gates
        if self.read_only_port is not None:
            result['readOnlyPort'] = self.read_only_port
        if self.cpu_cfs_quota_period is not None:
            result['cpuCFSQuotaPeriod'] = self.cpu_cfs_quota_period
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeployCustomConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dockerConfig') is not None:
            self.docker_config = DockerConfig().from_dict(m.get('dockerConfig'))
        if m.get('containerdConfig') is not None:
            self.containerd_config = ContainerdConfig().from_dict(m.get('containerdConfig'))
        if m.get('kubeletRootDir') is not None:
            self.kubelet_root_dir = m.get('kubeletRootDir')
        if m.get('registryPullQPS') is not None:
            self.registry_pull_qps = m.get('registryPullQPS')
        if m.get('registryBurst') is not None:
            self.registry_burst = m.get('registryBurst')
        if m.get('podPidsLimit') is not None:
            self.pod_pids_limit = m.get('podPidsLimit')
        if m.get('eventRecordQPS') is not None:
            self.event_record_qps = m.get('eventRecordQPS')
        if m.get('eventBurst') is not None:
            self.event_burst = m.get('eventBurst')
        if m.get('kubeAPIQPS') is not None:
            self.kube_apiqps = m.get('kubeAPIQPS')
        if m.get('kubeAPIBurst') is not None:
            self.kube_api_burst = m.get('kubeAPIBurst')
        if m.get('maxPods') is not None:
            self.max_pods = m.get('maxPods')
        if m.get('cpuManagerPolicy') is not None:
            self.cpu_manager_policy = m.get('cpuManagerPolicy')
        if m.get('topologyManagerScope') is not None:
            self.topology_manager_scope = m.get('topologyManagerScope')
        if m.get('topologyManagerPolicy') is not None:
            self.topology_manager_policy = m.get('topologyManagerPolicy')
        if m.get('cpuCFSQuota') is not None:
            self.cpu_cfs_quota = m.get('cpuCFSQuota')
        if m.get('postUserScriptFailedAutoCordon') is not None:
            self.post_user_script_failed_auto_cordon = m.get('postUserScriptFailedAutoCordon')
        if m.get('kubeletBindAddressType') is not None:
            self.kubelet_bind_address_type = m.get('kubeletBindAddressType')
        if m.get('EnableResourceReserved') is not None:
            self.enable_resource_reserved = m.get('EnableResourceReserved')
        if m.get('kubeReserved') is not None:
            self.kube_reserved = m.get('kubeReserved')
        if m.get('enableCordon') is not None:
            self.enable_cordon = m.get('enableCordon')
        if m.get('preUserScript') is not None:
            self.pre_user_script = m.get('preUserScript')
        if m.get('postUserScript') is not None:
            self.post_user_script = m.get('postUserScript')
        if m.get('kataConfig') is not None:
            self.kata_config = KataConfig().from_dict(m.get('kataConfig'))
        if m.get('resolvConf') is not None:
            self.resolv_conf = m.get('resolvConf')
        if m.get('allowedUnsafeSysctls') is not None:
            self.allowed_unsafe_sysctls = m.get('allowedUnsafeSysctls')
        if m.get('serializeImagePulls') is not None:
            self.serialize_image_pulls = m.get('serializeImagePulls')
        if m.get('evictionHard') is not None:
            self.eviction_hard = m.get('evictionHard')
        if m.get('evictionSoft') is not None:
            self.eviction_soft = m.get('evictionSoft')
        if m.get('evictionSoftGracePeriod') is not None:
            self.eviction_soft_grace_period = m.get('evictionSoftGracePeriod')
        if m.get('containerLogMaxFiles') is not None:
            self.container_log_max_files = m.get('containerLogMaxFiles')
        if m.get('containerLogMaxSize') is not None:
            self.container_log_max_size = m.get('containerLogMaxSize')
        if m.get('featureGates') is not None:
            self.feature_gates = m.get('featureGates')
        if m.get('readOnlyPort') is not None:
            self.read_only_port = m.get('readOnlyPort')
        if m.get('cpuCFSQuotaPeriod') is not None:
            self.cpu_cfs_quota_period = m.get('cpuCFSQuotaPeriod')
        return self
