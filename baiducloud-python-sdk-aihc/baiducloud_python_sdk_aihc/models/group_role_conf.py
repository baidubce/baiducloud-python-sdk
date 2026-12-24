"""
GroupRoleConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.role_resource_pool_conf import RoleResourcePoolConf

from baiducloud_python_sdk_aihc.models.storage_conf import StorageConf

from baiducloud_python_sdk_aihc.models.container_conf import ContainerConf

from baiducloud_python_sdk_aihc.models.log_conf import LogConf

from baiducloud_python_sdk_aihc.models.deploy_conf import DeployConf

from baiducloud_python_sdk_aihc.models.misc import Misc

from baiducloud_python_sdk_aihc.models.llm_scheduler_conf import LlmSchedulerConf

from baiducloud_python_sdk_aihc.models.alert_conf import AlertConf


class GroupRoleConf(AbstractModel):
    """
    GroupRoleConf
    """

    def __init__(
        self,
        role_name=None,
        accelerator_type=None,
        workload_type=None,
        instance_count=None,
        resource_pool=None,
        storage=None,
        containers=None,
        log=None,
        deploy=None,
        misc=None,
        llm_scheduler=None,
        alert_conf=None,
    ):
        """
        Initialize GroupRoleConf instance.

        :param role_name: role_name attribute
        :type role_name: str (optional)

        :param accelerator_type: 条件必填。加速芯片类型，容器申请了加速卡时必填
        :type accelerator_type: str (optional)

        :param workload_type: 选填。取值 \"\"（默认）、fed、deployment
        :type workload_type: str (optional)

        :param instance_count: 必填。部署实例数，取值>=0
        :type instance_count: int (optional)

        :param resource_pool: resource_pool attribute
        :type resource_pool: RoleResourcePoolConf (optional)

        :param storage: storage attribute
        :type storage: StorageConf (optional)

        :param containers: 必填。容器信息，至少1个。开启调度器时每个角色只能有1个容器，且该容器只能暴露1个端口，两个角色的端口必须相同
        :type containers: List[ContainerConf] (optional)

        :param log: log attribute
        :type log: LogConf (optional)

        :param deploy: deploy attribute
        :type deploy: DeployConf (optional)

        :param misc: misc attribute
        :type misc: Misc (optional)

        :param llm_scheduler: llm_scheduler attribute
        :type llm_scheduler: LlmSchedulerConf (optional)

        :param alert_conf: alert_conf attribute
        :type alert_conf: AlertConf (optional)
        """
        super().__init__()
        self.role_name = role_name
        self.accelerator_type = accelerator_type
        self.workload_type = workload_type
        self.instance_count = instance_count
        self.resource_pool = resource_pool
        self.storage = storage
        self.containers = containers
        self.log = log
        self.deploy = deploy
        self.misc = misc
        self.llm_scheduler = llm_scheduler
        self.alert_conf = alert_conf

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
        if self.role_name is not None:
            result['roleName'] = self.role_name
        if self.accelerator_type is not None:
            result['acceleratorType'] = self.accelerator_type
        if self.workload_type is not None:
            result['workloadType'] = self.workload_type
        if self.instance_count is not None:
            result['instanceCount'] = self.instance_count
        if self.resource_pool is not None:
            result['resourcePool'] = self.resource_pool.to_dict()
        if self.storage is not None:
            result['storage'] = self.storage.to_dict()
        if self.containers is not None:
            result['containers'] = [i.to_dict() for i in self.containers]
        if self.log is not None:
            result['log'] = self.log.to_dict()
        if self.deploy is not None:
            result['deploy'] = self.deploy.to_dict()
        if self.misc is not None:
            result['misc'] = self.misc.to_dict()
        if self.llm_scheduler is not None:
            result['llmScheduler'] = self.llm_scheduler.to_dict()
        if self.alert_conf is not None:
            result['alertConf'] = self.alert_conf.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GroupRoleConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('roleName') is not None:
            self.role_name = m.get('roleName')
        if m.get('acceleratorType') is not None:
            self.accelerator_type = m.get('acceleratorType')
        if m.get('workloadType') is not None:
            self.workload_type = m.get('workloadType')
        if m.get('instanceCount') is not None:
            self.instance_count = m.get('instanceCount')
        if m.get('resourcePool') is not None:
            self.resource_pool = RoleResourcePoolConf().from_dict(m.get('resourcePool'))
        if m.get('storage') is not None:
            self.storage = StorageConf().from_dict(m.get('storage'))
        if m.get('containers') is not None:
            self.containers = [ContainerConf().from_dict(i) for i in m.get('containers')]
        if m.get('log') is not None:
            self.log = LogConf().from_dict(m.get('log'))
        if m.get('deploy') is not None:
            self.deploy = DeployConf().from_dict(m.get('deploy'))
        if m.get('misc') is not None:
            self.misc = Misc().from_dict(m.get('misc'))
        if m.get('llmScheduler') is not None:
            self.llm_scheduler = LlmSchedulerConf().from_dict(m.get('llmScheduler'))
        if m.get('alertConf') is not None:
            self.alert_conf = AlertConf().from_dict(m.get('alertConf'))
        return self
