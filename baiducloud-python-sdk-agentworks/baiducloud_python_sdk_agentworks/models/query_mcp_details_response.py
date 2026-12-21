"""
Request entity for QueryMcpDetailsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_agentworks.models.mcp_remote_resp import McpRemoteResp
from baiducloud_python_sdk_agentworks.models.mcp_local_resp import McpLocalResp


class QueryMcpDetailsResponse(BceResponse):
    """
    QueryMcpDetailsResponse
    """

    def __init__(
        self,
        mcp_id=None,
        name=None,
        description=None,
        server_type=None,
        transport=None,
        enabled=None,
        version=None,
        endpoint=None,
        bound_agent_num=None,
        create_time=None,
        update_time=None,
        remote=None,
        local=None,
    ):
        """
        Initialize QueryMcpDetailsResponse response.

        :param mcp_id: MCP 资源 ID。
        :type mcp_id: str (optional)

        :param name: 名称。
        :type name: str (optional)

        :param description: 描述。
        :type description: str (optional)

        :param server_type: REMOTE 或 LOCAL。
        :type server_type: str (optional)

        :param transport: STREAMABLE_HTTP、SSE 或 STDIO。
        :type transport: str (optional)

        :param enabled: 是否启用。
        :type enabled: bool (optional)

        :param version: 配置版本。
        :type version: int (optional)

        :param endpoint: 一行摘要，远程为 url，本地为命令行。
        :type endpoint: str (optional)

        :param bound_agent_num: 绑定该 MCP 的 Agent 数。
        :type bound_agent_num: int (optional)

        :param create_time: 创建时间，RFC3339 UTC。
        :type create_time: str (optional)

        :param update_time: 更新时间，RFC3339 UTC。
        :type update_time: str (optional)

        :param remote: remote field
        :type remote: McpRemoteResp (optional)

        :param local: local field
        :type local: McpLocalResp (optional)
        """
        super().__init__()
        self.mcp_id = mcp_id
        self.name = name
        self.description = description
        self.server_type = server_type
        self.transport = transport
        self.enabled = enabled
        self.version = version
        self.endpoint = endpoint
        self.bound_agent_num = bound_agent_num
        self.create_time = create_time
        self.update_time = update_time
        self.remote = remote
        self.local = local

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
        if self.mcp_id is not None:
            result['mcpId'] = self.mcp_id
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.server_type is not None:
            result['serverType'] = self.server_type
        if self.transport is not None:
            result['transport'] = self.transport
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.version is not None:
            result['version'] = self.version
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint
        if self.bound_agent_num is not None:
            result['boundAgentNum'] = self.bound_agent_num
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.update_time is not None:
            result['updateTime'] = self.update_time
        if self.remote is not None:
            result['remote'] = self.remote.to_dict()
        if self.local is not None:
            result['local'] = self.local.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryMcpDetailsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('mcpId') is not None:
            self.mcp_id = m.get('mcpId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('serverType') is not None:
            self.server_type = m.get('serverType')
        if m.get('transport') is not None:
            self.transport = m.get('transport')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('version') is not None:
            self.version = m.get('version')
        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')
        if m.get('boundAgentNum') is not None:
            self.bound_agent_num = m.get('boundAgentNum')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')
        if m.get('remote') is not None:
            self.remote = McpRemoteResp().from_dict(m.get('remote'))
        if m.get('local') is not None:
            self.local = McpLocalResp().from_dict(m.get('local'))
        return self
