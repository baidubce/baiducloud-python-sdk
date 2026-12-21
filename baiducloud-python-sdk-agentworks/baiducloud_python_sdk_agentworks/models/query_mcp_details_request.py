"""
Request entity for QueryMcpDetailsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryMcpDetailsRequest(AbstractModel):
    """
    Request entity for QueryMcpDetailsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, mcp_id):
        """
        Initialize QueryMcpDetailsRequest request entity.

        :param mcp_id: MCP 资源 ID（mcp- 前缀）。
        :type mcp_id: str (required)
        """
        super().__init__()
        self.mcp_id = mcp_id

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryMcpDetailsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('mcpId') is not None:
            self.mcp_id = m.get('mcpId')
        return self
