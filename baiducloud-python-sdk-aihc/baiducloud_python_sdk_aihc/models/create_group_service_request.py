"""
Request entity for CreateGroupServiceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_aihc.models.group_ai_gateway_conf import GroupAiGatewayConf
from baiducloud_python_sdk_aihc.models.group_role_conf import GroupRoleConf
from baiducloud_python_sdk_aihc.models.llm_scheduler_conf import LlmSchedulerConf
from baiducloud_python_sdk_aihc.models.public_model_conf import PublicModelConf


class CreateGroupServiceRequest(AbstractModel):
    """
    Request entity for CreateGroupServiceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, group_name, ai_gateway, roles, client_token=None, llm_scheduler=None, description=None, public_model=None
    ):
        """
        Initialize CreateGroupServiceRequest request entity.

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param group_name: group_name parameter
        :type group_name: str (required)

        :param ai_gateway: ai_gateway parameter
        :type ai_gateway: GroupAiGatewayConf (required)

        :param roles: 角色列表，至少1个；启用调度器时必须恰好2个角色、各1个容器和同一个端口。PD分离场景使用prefill和decode
        :type roles: List[GroupRoleConf] (required)

        :param llm_scheduler: llm_scheduler parameter
        :type llm_scheduler: LlmSchedulerConf (optional)

        :param description: 服务组描述，长度不超过 200 个字符
        :type description: str (optional)

        :param public_model: public_model parameter
        :type public_model: PublicModelConf (optional)
        """
        super().__init__()
        self.client_token = client_token
        self.group_name = group_name
        self.ai_gateway = ai_gateway
        self.roles = roles
        self.llm_scheduler = llm_scheduler
        self.description = description
        self.public_model = public_model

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
        if self.group_name is not None:
            result['groupName'] = self.group_name
        if self.ai_gateway is not None:
            result['aiGateway'] = self.ai_gateway.to_dict()
        if self.roles is not None:
            result['roles'] = [i.to_dict() for i in self.roles]
        if self.llm_scheduler is not None:
            result['llmScheduler'] = self.llm_scheduler.to_dict()
        if self.description is not None:
            result['description'] = self.description
        if self.public_model is not None:
            result['publicModel'] = self.public_model.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateGroupServiceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')
        if m.get('aiGateway') is not None:
            self.ai_gateway = GroupAiGatewayConf().from_dict(m.get('aiGateway'))
        if m.get('roles') is not None:
            self.roles = [GroupRoleConf().from_dict(i) for i in m.get('roles')]
        if m.get('llmScheduler') is not None:
            self.llm_scheduler = LlmSchedulerConf().from_dict(m.get('llmScheduler'))
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('publicModel') is not None:
            self.public_model = PublicModelConf().from_dict(m.get('publicModel'))
        return self
