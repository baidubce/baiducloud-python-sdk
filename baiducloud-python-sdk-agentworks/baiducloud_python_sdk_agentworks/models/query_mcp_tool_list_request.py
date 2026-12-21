"""
Request entity for QueryMcpToolListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_agentworks.models.mcp_remote import McpRemote


class QueryMcpToolListRequest(AbstractModel):
    """
    Request entity for QueryMcpToolListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, mcp_id=None, remote=None):
        """
        Initialize QueryMcpToolListRequest request entity.

        :param mcp_id: 查询已保存的 MCP。与 remote 二选一。
        :type mcp_id: str (optional)

        :param remote: remote parameter
        :type remote: McpRemote (optional)
        """
        super().__init__()
        self.mcp_id = mcp_id
        self.remote = remote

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
        if self.remote is not None:
            result['remote'] = self.remote.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryMcpToolListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('mcpId') is not None:
            self.mcp_id = m.get('mcpId')
        if m.get('remote') is not None:
            self.remote = McpRemote().from_dict(m.get('remote'))
        return self
