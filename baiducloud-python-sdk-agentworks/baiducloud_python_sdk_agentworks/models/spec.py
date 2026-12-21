"""
Spec information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_agentworks.models.model import Model

from baiducloud_python_sdk_agentworks.models.limits import Limits

from baiducloud_python_sdk_agentworks.models.network import Network

from baiducloud_python_sdk_agentworks.models.memory_space_binding import MemorySpaceBinding

from baiducloud_python_sdk_agentworks.models.harness_config import HarnessConfig


class Spec(AbstractModel):
    """
    Spec
    """

    def __init__(
        self,
        harness_type=None,
        harness_version=None,
        model=None,
        system_prompt=None,
        skills=None,
        setup_script=None,
        capabilities=None,
        limits=None,
        network=None,
        memory_spaces=None,
        mcp_servers=None,
        harness_config=None,
    ):
        """
        Initialize Spec instance.

        :param harness_type: 内核类型，可选值：opencode、codex。
        :type harness_type: str (optional)

        :param harness_version: harness_version attribute
        :type harness_version: str (optional)

        :param model: model attribute
        :type model: Model (optional)

        :param system_prompt: 自定义系统提示词，支持 {{name}} 引用 Agent 名称。
        :type system_prompt: str (optional)

        :param skills: 技能引用列表，格式见 Skills。省略或传空数组表示不配置技能。
        :type skills: List[str] (optional)

        :param setup_script: setup_script attribute
        :type setup_script: str (optional)

        :param capabilities: 声明式能力扩展，取值见 Capabilities。省略表示不声明任何扩展能力。
        :type capabilities: List[str] (optional)

        :param limits: limits attribute
        :type limits: Limits (optional)

        :param network: network attribute
        :type network: Network (optional)

        :param memory_spaces: 绑定的长期记忆空间，结构见 MemorySpaceBinding。省略表示没有记忆。
        :type memory_spaces: List[MemorySpaceBinding] (optional)

        :param mcp_servers: 绑定的 MCP 资源 ID 列表（mcp- 前缀）。引用不存在或已禁用的 MCP 返回 400。
        :type mcp_servers: List[str] (optional)

        :param harness_config: harness_config attribute
        :type harness_config: HarnessConfig (optional)
        """
        super().__init__()
        self.harness_type = harness_type
        self.harness_version = harness_version
        self.model = model
        self.system_prompt = system_prompt
        self.skills = skills
        self.setup_script = setup_script
        self.capabilities = capabilities
        self.limits = limits
        self.network = network
        self.memory_spaces = memory_spaces
        self.mcp_servers = mcp_servers
        self.harness_config = harness_config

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
        if self.harness_type is not None:
            result['harnessType'] = self.harness_type
        if self.harness_version is not None:
            result['harnessVersion'] = self.harness_version
        if self.model is not None:
            result['model'] = self.model.to_dict()
        if self.system_prompt is not None:
            result['systemPrompt'] = self.system_prompt
        if self.skills is not None:
            result['skills'] = self.skills
        if self.setup_script is not None:
            result['setupScript'] = self.setup_script
        if self.capabilities is not None:
            result['capabilities'] = self.capabilities
        if self.limits is not None:
            result['limits'] = self.limits.to_dict()
        if self.network is not None:
            result['network'] = self.network.to_dict()
        if self.memory_spaces is not None:
            result['memorySpaces'] = [i.to_dict() for i in self.memory_spaces]
        if self.mcp_servers is not None:
            result['mcpServers'] = self.mcp_servers
        if self.harness_config is not None:
            result['harnessConfig'] = self.harness_config.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Spec

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('harnessType') is not None:
            self.harness_type = m.get('harnessType')
        if m.get('harnessVersion') is not None:
            self.harness_version = m.get('harnessVersion')
        if m.get('model') is not None:
            self.model = Model().from_dict(m.get('model'))
        if m.get('systemPrompt') is not None:
            self.system_prompt = m.get('systemPrompt')
        if m.get('skills') is not None:
            self.skills = m.get('skills')
        if m.get('setupScript') is not None:
            self.setup_script = m.get('setupScript')
        if m.get('capabilities') is not None:
            self.capabilities = m.get('capabilities')
        if m.get('limits') is not None:
            self.limits = Limits().from_dict(m.get('limits'))
        if m.get('network') is not None:
            self.network = Network().from_dict(m.get('network'))
        if m.get('memorySpaces') is not None:
            self.memory_spaces = [MemorySpaceBinding().from_dict(i) for i in m.get('memorySpaces')]
        if m.get('mcpServers') is not None:
            self.mcp_servers = m.get('mcpServers')
        if m.get('harnessConfig') is not None:
            self.harness_config = HarnessConfig().from_dict(m.get('harnessConfig'))
        return self
