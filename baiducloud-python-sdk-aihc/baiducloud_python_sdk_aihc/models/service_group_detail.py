"""
ServiceGroupDetail information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.resource_pool_conf import ResourcePoolConf

from baiducloud_python_sdk_aihc.models.group_ai_gateway_conf import GroupAiGatewayConf

from baiducloud_python_sdk_aihc.models.role_brief import RoleBrief

from baiducloud_python_sdk_aihc.models.llm_scheduler_conf import LlmSchedulerConf

from baiducloud_python_sdk_aihc.models.ins_info import InsInfo

from baiducloud_python_sdk_aihc.models.public_model_conf import PublicModelConf


class ServiceGroupDetail(AbstractModel):
    """
    ServiceGroupDetail
    """

    def __init__(
        self,
        service_group_id=None,
        group_name=None,
        resource_pool=None,
        ai_gateway=None,
        roles=None,
        llm_scheduler=None,
        llm_scheduler_instances=None,
        public_model=None,
        description=None,
        creator=None,
        created_at=None,
        updated_at=None,
        traffic_strategy_id=None,
        traffic_strategy_port=None,
    ):
        """
        Initialize ServiceGroupDetail instance.

        :param service_group_id: 服务组ID
        :type service_group_id: str (optional)

        :param group_name: 服务组名称
        :type group_name: str (optional)

        :param resource_pool: resource_pool attribute
        :type resource_pool: ResourcePoolConf (optional)

        :param ai_gateway: ai_gateway attribute
        :type ai_gateway: GroupAiGatewayConf (optional)

        :param roles: 各角色概要
        :type roles: List[RoleBrief] (optional)

        :param llm_scheduler: llm_scheduler attribute
        :type llm_scheduler: LlmSchedulerConf (optional)

        :param llm_scheduler_instances: 调度器实例列表，没有启用调度器时不返回
        :type llm_scheduler_instances: List[InsInfo] (optional)

        :param public_model: public_model attribute
        :type public_model: PublicModelConf (optional)

        :param description: 服务组描述，为空时不返回
        :type description: str (optional)

        :param creator: 创建者，即发起创建请求的IAM用户名
        :type creator: str (optional)

        :param created_at: 创建时间，Unix秒
        :type created_at: int (optional)

        :param updated_at: 更新时间，Unix秒
        :type updated_at: int (optional)

        :param traffic_strategy_id: 关联的流量策略ID，没有关联时不返回
        :type traffic_strategy_id: str (optional)

        :param traffic_strategy_port: 流量策略端口，没有关联时不返回
        :type traffic_strategy_port: int (optional)
        """
        super().__init__()
        self.service_group_id = service_group_id
        self.group_name = group_name
        self.resource_pool = resource_pool
        self.ai_gateway = ai_gateway
        self.roles = roles
        self.llm_scheduler = llm_scheduler
        self.llm_scheduler_instances = llm_scheduler_instances
        self.public_model = public_model
        self.description = description
        self.creator = creator
        self.created_at = created_at
        self.updated_at = updated_at
        self.traffic_strategy_id = traffic_strategy_id
        self.traffic_strategy_port = traffic_strategy_port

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
        if self.service_group_id is not None:
            result['serviceGroupId'] = self.service_group_id
        if self.group_name is not None:
            result['groupName'] = self.group_name
        if self.resource_pool is not None:
            result['resourcePool'] = self.resource_pool.to_dict()
        if self.ai_gateway is not None:
            result['aiGateway'] = self.ai_gateway.to_dict()
        if self.roles is not None:
            result['roles'] = [i.to_dict() for i in self.roles]
        if self.llm_scheduler is not None:
            result['llmScheduler'] = self.llm_scheduler.to_dict()
        if self.llm_scheduler_instances is not None:
            result['llmSchedulerInstances'] = [i.to_dict() for i in self.llm_scheduler_instances]
        if self.public_model is not None:
            result['publicModel'] = self.public_model.to_dict()
        if self.description is not None:
            result['description'] = self.description
        if self.creator is not None:
            result['creator'] = self.creator
        if self.created_at is not None:
            result['createdAt'] = self.created_at
        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at
        if self.traffic_strategy_id is not None:
            result['trafficStrategyId'] = self.traffic_strategy_id
        if self.traffic_strategy_port is not None:
            result['trafficStrategyPort'] = self.traffic_strategy_port
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ServiceGroupDetail

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceGroupId') is not None:
            self.service_group_id = m.get('serviceGroupId')
        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')
        if m.get('resourcePool') is not None:
            self.resource_pool = ResourcePoolConf().from_dict(m.get('resourcePool'))
        if m.get('aiGateway') is not None:
            self.ai_gateway = GroupAiGatewayConf().from_dict(m.get('aiGateway'))
        if m.get('roles') is not None:
            self.roles = [RoleBrief().from_dict(i) for i in m.get('roles')]
        if m.get('llmScheduler') is not None:
            self.llm_scheduler = LlmSchedulerConf().from_dict(m.get('llmScheduler'))
        if m.get('llmSchedulerInstances') is not None:
            self.llm_scheduler_instances = [InsInfo().from_dict(i) for i in m.get('llmSchedulerInstances')]
        if m.get('publicModel') is not None:
            self.public_model = PublicModelConf().from_dict(m.get('publicModel'))
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('creator') is not None:
            self.creator = m.get('creator')
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')
        if m.get('trafficStrategyId') is not None:
            self.traffic_strategy_id = m.get('trafficStrategyId')
        if m.get('trafficStrategyPort') is not None:
            self.traffic_strategy_port = m.get('trafficStrategyPort')
        return self
