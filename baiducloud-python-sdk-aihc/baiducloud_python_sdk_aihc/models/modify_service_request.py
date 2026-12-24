"""
Request entity for ModifyServiceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_aihc.models.resource_pool_conf import ResourcePoolConf
from baiducloud_python_sdk_aihc.models.storage_conf import StorageConf
from baiducloud_python_sdk_aihc.models.container_conf import ContainerConf
from baiducloud_python_sdk_aihc.models.access_conf import AccessConf
from baiducloud_python_sdk_aihc.models.log_conf import LogConf
from baiducloud_python_sdk_aihc.models.deploy_conf import DeployConf
from baiducloud_python_sdk_aihc.models.misc import Misc
from baiducloud_python_sdk_aihc.models.hpa_conf import HPAConf
from baiducloud_python_sdk_aihc.models.llm_scheduler_conf import LlmSchedulerConf
from baiducloud_python_sdk_aihc.models.alert_conf import AlertConf


class ModifyServiceRequest(AbstractModel):
    """
    Request entity for ModifyServiceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        service_id,
        name,
        workload_type,
        instance_count,
        resource_pool,
        containers,
        description=None,
        accelerator_type=None,
        storage=None,
        access=None,
        log=None,
        deploy=None,
        misc=None,
        hpa=None,
        llm_scheduler=None,
        alert_conf=None,
        group_name=None,
        role_name=None,
    ):
        """
        Initialize ModifyServiceRequest request entity.

        :param service_id: service_id parameter
        :type service_id: str (required)

        :param description: description parameter
        :type description: str (optional)

        :param name: 服务名称，须与原服务一致，不可修改
        :type name: str (required)

        :param accelerator_type: 容器申请加速卡时必填；CPU服务可为空，建议保留当前配置
        :type accelerator_type: str (optional)

        :param workload_type: 须与原服务一致，不可修改
        :type workload_type: str (required)

        :param instance_count: 部署实例数，取值>=0
        :type instance_count: int (required)

        :param resource_pool: resource_pool parameter
        :type resource_pool: ResourcePoolConf (required)

        :param storage: storage parameter
        :type storage: StorageConf (optional)

        :param containers: 服务容器信息，至少1个；需符合队列模板和单容器挂载加速卡等约束
        :type containers: List[ContainerConf] (required)

        :param access: access parameter
        :type access: AccessConf (optional)

        :param log: log parameter
        :type log: LogConf (optional)

        :param deploy: deploy parameter
        :type deploy: DeployConf (optional)

        :param misc: misc parameter
        :type misc: Misc (optional)

        :param hpa: hpa parameter
        :type hpa: HPAConf (optional)

        :param llm_scheduler: llm_scheduler parameter
        :type llm_scheduler: LlmSchedulerConf (optional)

        :param alert_conf: alert_conf parameter
        :type alert_conf: AlertConf (optional)

        :param group_name: 服务所属分组；后端保留原值，不支持通过此接口改分组
        :type group_name: str (optional)

        :param role_name: 组内角色名称；建议保留当前值，不能据字段可发送推断角色改名受支持
        :type role_name: str (optional)
        """
        super().__init__()
        self.service_id = service_id
        self.description = description
        self.name = name
        self.accelerator_type = accelerator_type
        self.workload_type = workload_type
        self.instance_count = instance_count
        self.resource_pool = resource_pool
        self.storage = storage
        self.containers = containers
        self.access = access
        self.log = log
        self.deploy = deploy
        self.misc = misc
        self.hpa = hpa
        self.llm_scheduler = llm_scheduler
        self.alert_conf = alert_conf
        self.group_name = group_name
        self.role_name = role_name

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
        if self.name is not None:
            result['name'] = self.name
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
        if self.access is not None:
            result['access'] = self.access.to_dict()
        if self.log is not None:
            result['log'] = self.log.to_dict()
        if self.deploy is not None:
            result['deploy'] = self.deploy.to_dict()
        if self.misc is not None:
            result['misc'] = self.misc.to_dict()
        if self.hpa is not None:
            result['hpa'] = self.hpa.to_dict()
        if self.llm_scheduler is not None:
            result['llmScheduler'] = self.llm_scheduler.to_dict()
        if self.alert_conf is not None:
            result['alertConf'] = self.alert_conf.to_dict()
        if self.group_name is not None:
            result['groupName'] = self.group_name
        if self.role_name is not None:
            result['roleName'] = self.role_name
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ModifyServiceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('acceleratorType') is not None:
            self.accelerator_type = m.get('acceleratorType')
        if m.get('workloadType') is not None:
            self.workload_type = m.get('workloadType')
        if m.get('instanceCount') is not None:
            self.instance_count = m.get('instanceCount')
        if m.get('resourcePool') is not None:
            self.resource_pool = ResourcePoolConf().from_dict(m.get('resourcePool'))
        if m.get('storage') is not None:
            self.storage = StorageConf().from_dict(m.get('storage'))
        if m.get('containers') is not None:
            self.containers = [ContainerConf().from_dict(i) for i in m.get('containers')]
        if m.get('access') is not None:
            self.access = AccessConf().from_dict(m.get('access'))
        if m.get('log') is not None:
            self.log = LogConf().from_dict(m.get('log'))
        if m.get('deploy') is not None:
            self.deploy = DeployConf().from_dict(m.get('deploy'))
        if m.get('misc') is not None:
            self.misc = Misc().from_dict(m.get('misc'))
        if m.get('hpa') is not None:
            self.hpa = HPAConf().from_dict(m.get('hpa'))
        if m.get('llmScheduler') is not None:
            self.llm_scheduler = LlmSchedulerConf().from_dict(m.get('llmScheduler'))
        if m.get('alertConf') is not None:
            self.alert_conf = AlertConf().from_dict(m.get('alertConf'))
        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')
        if m.get('roleName') is not None:
            self.role_name = m.get('roleName')
        return self
