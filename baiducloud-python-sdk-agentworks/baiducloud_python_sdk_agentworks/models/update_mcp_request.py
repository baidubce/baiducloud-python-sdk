"""
Request entity for UpdateMcpRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_agentworks.models.mcp_remote import McpRemote
from baiducloud_python_sdk_agentworks.models.mcp_local import McpLocal


class UpdateMcpRequest(AbstractModel):
    """
    Request entity for UpdateMcpRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, mcp_id, version, description=None, enabled=None, remote=None, local=None):
        """
        Initialize UpdateMcpRequest request entity.

        :param mcp_id: MCP 资源 ID（mcp- 前缀）。
        :type mcp_id: str (required)

        :param version: 乐观锁版本号，传入读取到的版本。与当前版本不一致时返回 409 McpVersionConflict。
        :type version: int (required)

        :param description: 描述，不超过 512 字符。
        :type description: str (optional)

        :param enabled: 是否启用。
        :type enabled: bool (optional)

        :param remote: remote parameter
        :type remote: McpRemote (optional)

        :param local: local parameter
        :type local: McpLocal (optional)
        """
        super().__init__()
        self.mcp_id = mcp_id
        self.version = version
        self.description = description
        self.enabled = enabled
        self.remote = remote
        self.local = local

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
        if self.mcp_id is not None:
            result['mcpId'] = self.mcp_id
        if self.version is not None:
            result['version'] = self.version
        if self.description is not None:
            result['description'] = self.description
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.remote is not None:
            result['remote'] = self.remote.to_dict()
        if self.local is not None:
            result['local'] = self.local.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateMcpRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('mcpId') is not None:
            self.mcp_id = m.get('mcpId')
        if m.get('version') is not None:
            self.version = m.get('version')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('remote') is not None:
            self.remote = McpRemote().from_dict(m.get('remote'))
        if m.get('local') is not None:
            self.local = McpLocal().from_dict(m.get('local'))
        return self
