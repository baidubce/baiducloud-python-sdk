"""
Request entity for QueryAgentDetailsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_agentworks.models.agent_def import AgentDef


class QueryAgentDetailsResponse(BceResponse):
    """
    QueryAgentDetailsResponse
    """

    def __init__(
        self,
        agent_id=None,
        agent_name=None,
        description=None,
        version=None,
        harness_type=None,
        create_time=None,
        update_time=None,
        status=None,
        agentworks_def=None,
    ):
        """
        Initialize QueryAgentDetailsResponse response.

        :param agent_id: 资源 ID，ag- 前缀。
        :type agent_id: str (optional)

        :param agent_name: Agent 名称。
        :type agent_name: str (optional)

        :param description: Agent 描述，可为空串。
        :type description: str (optional)

        :param version: 配置版本。
        :type version: int (optional)

        :param harness_type: 内核类型。
        :type harness_type: str (optional)

        :param create_time: 创建时间，RFC3339 UTC。
        :type create_time: str (optional)

        :param update_time: 更新时间，RFC3339 UTC。
        :type update_time: str (optional)

        :param status: Agent 状态：creating、created、failed、deleting。
        :type status: str (optional)

        :param agentworks_def: agentworks_def field
        :type agentworks_def: AgentDef (optional)
        """
        super().__init__()
        self.agent_id = agent_id
        self.agent_name = agent_name
        self.description = description
        self.version = version
        self.harness_type = harness_type
        self.create_time = create_time
        self.update_time = update_time
        self.status = status
        self.agentworks_def = agentworks_def

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.agent_id is not None:
            result['agentId'] = self.agent_id
        if self.agent_name is not None:
            result['agentName'] = self.agent_name
        if self.description is not None:
            result['description'] = self.description
        if self.version is not None:
            result['version'] = self.version
        if self.harness_type is not None:
            result['harnessType'] = self.harness_type
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.update_time is not None:
            result['updateTime'] = self.update_time
        if self.status is not None:
            result['status'] = self.status
        if self.agentworks_def is not None:
            result['def'] = self.agentworks_def.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryAgentDetailsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        if m.get('agentName') is not None:
            self.agent_name = m.get('agentName')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('version') is not None:
            self.version = m.get('version')
        if m.get('harnessType') is not None:
            self.harness_type = m.get('harnessType')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('def') is not None:
            self.agentworks_def = AgentDef().from_dict(m.get('def'))
        return self
