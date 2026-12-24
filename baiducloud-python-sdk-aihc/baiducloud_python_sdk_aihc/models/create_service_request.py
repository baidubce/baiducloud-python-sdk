"""
Request entity for CreateServiceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_aihc.models.log_conf import LogConf
from baiducloud_python_sdk_aihc.models.misc import Misc
from baiducloud_python_sdk_aihc.models.resource_pool_conf import ResourcePoolConf
from baiducloud_python_sdk_aihc.models.deploy_conf import DeployConf
from baiducloud_python_sdk_aihc.models.container_conf import ContainerConf
from baiducloud_python_sdk_aihc.models.storage_conf import StorageConf
from baiducloud_python_sdk_aihc.models.access_conf import AccessConf
from baiducloud_python_sdk_aihc.models.hpa_conf import HPAConf
from baiducloud_python_sdk_aihc.models.llm_scheduler_conf import LlmSchedulerConf
from baiducloud_python_sdk_aihc.models.alert_conf import AlertConf


class CreateServiceRequest(AbstractModel):
    """
    Request entity for CreateServiceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        resource_pool,
        name,
        containers,
        access,
        client_token=None,
        log=None,
        instance_count=None,
        misc=None,
        deploy=None,
        accelerator_type=None,
        workload_type=None,
        storage=None,
        hpa=None,
        llm_scheduler=None,
        alert_conf=None,
        group_name=None,
        role_name=None,
        description=None,
    ):
        """
        Initialize CreateServiceRequest request entity.

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param log: log parameter
        :type log: LogConf (optional)

        :param instance_count: 实例数量，>=0，省略为0；0表示暂不运行实例
        :type instance_count: int (optional)

        :param misc: misc parameter
        :type misc: Misc (optional)

        :param resource_pool: resource_pool parameter
        :type resource_pool: ResourcePoolConf (required)

        :param deploy: deploy parameter
        :type deploy: DeployConf (optional)

        :param name: name parameter
        :type name: str (required)

        :param accelerator_type: 加速卡类型；CPU部署可省略或为空，申请加速卡时必须填写与队列匹配的类型
        :type accelerator_type: str (optional)

        :param workload_type: 工作负载类型；空字符串为单机，fed为分布式推理，fed时misc.fedPodsPerIns必须>1
        :type workload_type: str (optional)

        :param containers: 容器配置列表，至少一个容器；容器名称和容器端口号不能重复
        :type containers: List[ContainerConf] (required)

        :param storage: storage parameter
        :type storage: StorageConf (optional)

        :param access: access parameter
        :type access: AccessConf (required)

        :param hpa: hpa parameter
        :type hpa: HPAConf (optional)

        :param llm_scheduler: llm_scheduler parameter
        :type llm_scheduler: LlmSchedulerConf (optional)

        :param alert_conf: alert_conf parameter
        :type alert_conf: AlertConf (optional)

        :param group_name: 共享模型中的分组关联字段；独立服务创建请省略，不等同于创建多角色服务
        :type group_name: str (optional)

        :param role_name: 共享模型中的角色关联字段；独立服务创建请省略，不可代替name
        :type role_name: str (optional)

        :param description: 服务描述，最多200个Unicode字符；省略为空字符串
        :type description: str (optional)
        """
        super().__init__()
        self.client_token = client_token
        self.log = log
        self.instance_count = instance_count
        self.misc = misc
        self.resource_pool = resource_pool
        self.deploy = deploy
        self.name = name
        self.accelerator_type = accelerator_type
        self.workload_type = workload_type
        self.containers = containers
        self.storage = storage
        self.access = access
        self.hpa = hpa
        self.llm_scheduler = llm_scheduler
        self.alert_conf = alert_conf
        self.group_name = group_name
        self.role_name = role_name
        self.description = description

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
        if self.log is not None:
            result['log'] = self.log.to_dict()
        if self.instance_count is not None:
            result['instanceCount'] = self.instance_count
        if self.misc is not None:
            result['misc'] = self.misc.to_dict()
        if self.resource_pool is not None:
            result['resourcePool'] = self.resource_pool.to_dict()
        if self.deploy is not None:
            result['deploy'] = self.deploy.to_dict()
        if self.name is not None:
            result['name'] = self.name
        if self.accelerator_type is not None:
            result['acceleratorType'] = self.accelerator_type
        if self.workload_type is not None:
            result['workloadType'] = self.workload_type
        if self.containers is not None:
            result['containers'] = [i.to_dict() for i in self.containers]
        if self.storage is not None:
            result['storage'] = self.storage.to_dict()
        if self.access is not None:
            result['access'] = self.access.to_dict()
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
        if self.description is not None:
            result['description'] = self.description
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateServiceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('log') is not None:
            self.log = LogConf().from_dict(m.get('log'))
        if m.get('instanceCount') is not None:
            self.instance_count = m.get('instanceCount')
        if m.get('misc') is not None:
            self.misc = Misc().from_dict(m.get('misc'))
        if m.get('resourcePool') is not None:
            self.resource_pool = ResourcePoolConf().from_dict(m.get('resourcePool'))
        if m.get('deploy') is not None:
            self.deploy = DeployConf().from_dict(m.get('deploy'))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('acceleratorType') is not None:
            self.accelerator_type = m.get('acceleratorType')
        if m.get('workloadType') is not None:
            self.workload_type = m.get('workloadType')
        if m.get('containers') is not None:
            self.containers = [ContainerConf().from_dict(i) for i in m.get('containers')]
        if m.get('storage') is not None:
            self.storage = StorageConf().from_dict(m.get('storage'))
        if m.get('access') is not None:
            self.access = AccessConf().from_dict(m.get('access'))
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
        if m.get('description') is not None:
            self.description = m.get('description')
        return self
