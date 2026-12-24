"""
ContainerConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.port_conf import PortConf

from baiducloud_python_sdk_aihc.models.env_conf import EnvConf

from baiducloud_python_sdk_aihc.models.image_conf import ImageConf

from baiducloud_python_sdk_aihc.models.volumn_mount_conf import VolumnMountConf

from baiducloud_python_sdk_aihc.models.probe_conf import ProbeConf

from baiducloud_python_sdk_aihc.models.probe_conf import ProbeConf

from baiducloud_python_sdk_aihc.models.probe_conf import ProbeConf

from baiducloud_python_sdk_aihc.models.lifecycle_handler_conf import LifecycleHandlerConf

from baiducloud_python_sdk_aihc.models.lifecycle_handler_conf import LifecycleHandlerConf


class ContainerConf(AbstractModel):
    """
    ContainerConf
    """

    def __init__(
        self,
        name=None,
        cpus=None,
        memory=None,
        accelerator_count=None,
        accelerator_cards=None,
        command=None,
        run_args=None,
        ports=None,
        envs=None,
        envs_conf=None,
        image=None,
        volume_mounts=None,
        readiness_probe=None,
        startups_probe=None,
        liveness_probe=None,
        post_start=None,
        pre_stop=None,
        is_init_container=None,
    ):
        """
        Initialize ContainerConf instance.

        :param name: 必填。容器名称，需满足正则表达式`^[a-z0-9]([-a-z0-9]*[a-z0-9])?$`，长度不高于63
        :type name: str (optional)

        :param cpus: 选填。CPU核数；未填写为0，使用显式资源配置时建议填写正整数。多角色服务禁止负数，实际资源需满足队列模板约束
        :type cpus: int (optional)

        :param memory: 选填。内存大小，单位GiB；未填写为0，使用显式资源配置时建议填写正整数。多角色服务禁止负数，实际资源需满足队列模板约束
        :type memory: int (optional)

        :param accelerator_count: 选填。加速卡数量（整数）>= 0。与acceleratorCards同时填写时以acceleratorCards为准
        :type accelerator_count: int (optional)

        :param accelerator_cards: accelerator_cards attribute
        :type accelerator_cards: float (optional)

        :param command: 选填。启动命令
        :type command: List[str] (optional)

        :param run_args: 选填。启动参数
        :type run_args: List[str] (optional)

        :param ports: 选填。容器暴露的端口，允许不暴露或暴露多个端口
        :type ports: List[PortConf] (optional)

        :param envs: 选填。环境变量
        :type envs: Dict[str, str] (optional)

        :param envs_conf: envs_conf attribute
        :type envs_conf: Dict[str, EnvConf] (optional)

        :param image: image attribute
        :type image: ImageConf (optional)

        :param volume_mounts: 选填。存储挂载，见请求示例
        :type volume_mounts: List[VolumnMountConf] (optional)

        :param readiness_probe: readiness_probe attribute
        :type readiness_probe: ProbeConf (optional)

        :param startups_probe: startups_probe attribute
        :type startups_probe: ProbeConf (optional)

        :param liveness_probe: liveness_probe attribute
        :type liveness_probe: ProbeConf (optional)

        :param post_start: post_start attribute
        :type post_start: LifecycleHandlerConf (optional)

        :param pre_stop: pre_stop attribute
        :type pre_stop: LifecycleHandlerConf (optional)

        :param is_init_container: 选填。是否为init容器，默认false
        :type is_init_container: bool (optional)
        """
        super().__init__()
        self.name = name
        self.cpus = cpus
        self.memory = memory
        self.accelerator_count = accelerator_count
        self.accelerator_cards = accelerator_cards
        self.command = command
        self.run_args = run_args
        self.ports = ports
        self.envs = envs
        self.envs_conf = envs_conf
        self.image = image
        self.volume_mounts = volume_mounts
        self.readiness_probe = readiness_probe
        self.startups_probe = startups_probe
        self.liveness_probe = liveness_probe
        self.post_start = post_start
        self.pre_stop = pre_stop
        self.is_init_container = is_init_container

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
        if self.name is not None:
            result['name'] = self.name
        if self.cpus is not None:
            result['cpus'] = self.cpus
        if self.memory is not None:
            result['memory'] = self.memory
        if self.accelerator_count is not None:
            result['acceleratorCount'] = self.accelerator_count
        if self.accelerator_cards is not None:
            result['acceleratorCards'] = self.accelerator_cards
        if self.command is not None:
            result['command'] = self.command
        if self.run_args is not None:
            result['runArgs'] = self.run_args
        if self.ports is not None:
            result['ports'] = [i.to_dict() for i in self.ports]
        if self.envs is not None:
            result['envs'] = self.envs
        if self.envs_conf is not None:
            result['envsConf'] = {k: v.to_dict() for k, v in self.envs_conf.items()}
        if self.image is not None:
            result['image'] = self.image.to_dict()
        if self.volume_mounts is not None:
            result['volumeMounts'] = [i.to_dict() for i in self.volume_mounts]
        if self.readiness_probe is not None:
            result['readinessProbe'] = self.readiness_probe.to_dict()
        if self.startups_probe is not None:
            result['startupsProbe'] = self.startups_probe.to_dict()
        if self.liveness_probe is not None:
            result['livenessProbe'] = self.liveness_probe.to_dict()
        if self.post_start is not None:
            result['postStart'] = self.post_start.to_dict()
        if self.pre_stop is not None:
            result['preStop'] = self.pre_stop.to_dict()
        if self.is_init_container is not None:
            result['isInitContainer'] = self.is_init_container
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ContainerConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('cpus') is not None:
            self.cpus = m.get('cpus')
        if m.get('memory') is not None:
            self.memory = m.get('memory')
        if m.get('acceleratorCount') is not None:
            self.accelerator_count = m.get('acceleratorCount')
        if m.get('acceleratorCards') is not None:
            self.accelerator_cards = m.get('acceleratorCards')
        if m.get('command') is not None:
            self.command = m.get('command')
        if m.get('runArgs') is not None:
            self.run_args = m.get('runArgs')
        if m.get('ports') is not None:
            self.ports = [PortConf().from_dict(i) for i in m.get('ports')]
        if m.get('envs') is not None:
            self.envs = m.get('envs')
        if m.get('envsConf') is not None:
            self.envs_conf = {k: EnvConf().from_dict(v) for k, v in m.get('envsConf').items()}
        if m.get('image') is not None:
            self.image = ImageConf().from_dict(m.get('image'))
        if m.get('volumeMounts') is not None:
            self.volume_mounts = [VolumnMountConf().from_dict(i) for i in m.get('volumeMounts')]
        if m.get('readinessProbe') is not None:
            self.readiness_probe = ProbeConf().from_dict(m.get('readinessProbe'))
        if m.get('startupsProbe') is not None:
            self.startups_probe = ProbeConf().from_dict(m.get('startupsProbe'))
        if m.get('livenessProbe') is not None:
            self.liveness_probe = ProbeConf().from_dict(m.get('livenessProbe'))
        if m.get('postStart') is not None:
            self.post_start = LifecycleHandlerConf().from_dict(m.get('postStart'))
        if m.get('preStop') is not None:
            self.pre_stop = LifecycleHandlerConf().from_dict(m.get('preStop'))
        if m.get('isInitContainer') is not None:
            self.is_init_container = m.get('isInitContainer')
        return self
