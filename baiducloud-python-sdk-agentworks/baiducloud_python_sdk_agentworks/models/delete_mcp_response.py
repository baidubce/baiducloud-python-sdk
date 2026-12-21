"""
Request entity for DeleteMcpResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DeleteMcpResponse(BceResponse):
    """
    DeleteMcpResponse
    """

    def __init__(self, mcp_id=None, name=None, version=None):
        """
        Initialize DeleteMcpResponse response.

        :param mcp_id: 被删除的 MCP 资源 ID。
        :type mcp_id: str (optional)

        :param name: 被删除的 MCP 名称。
        :type name: str (optional)

        :param version: 被删除时的配置版本。
        :type version: int (optional)
        """
        super().__init__()
        self.mcp_id = mcp_id
        self.name = name
        self.version = version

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
        if self.version is not None:
            result['version'] = self.version
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeleteMcpResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('mcpId') is not None:
            self.mcp_id = m.get('mcpId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('version') is not None:
            self.version = m.get('version')
        return self
