"""
Request entity for CreateMcpRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_agentworks.models.mcp_remote import McpRemote
from baiducloud_python_sdk_agentworks.models.mcp_local import McpLocal


class CreateMcpRequest(AbstractModel):
    """
    Request entity for CreateMcpRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, server_type, description=None, enabled=None, remote=None, local=None):
        """
        Initialize CreateMcpRequest request entity.

        :param name: name parameter
        :type name: str (required)

        :param description: 描述，不超过 512 字符。
        :type description: str (optional)

        :param server_type: REMOTE 或 LOCAL，创建后不可修改。
        :type server_type: str (required)

        :param enabled: 是否启用。
        :type enabled: bool (optional)

        :param remote: remote parameter
        :type remote: McpRemote (optional)

        :param local: local parameter
        :type local: McpLocal (optional)
        """
        super().__init__()
        self.name = name
        self.description = description
        self.server_type = server_type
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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.server_type is not None:
            result['serverType'] = self.server_type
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
        :rtype: CreateMcpRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('serverType') is not None:
            self.server_type = m.get('serverType')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('remote') is not None:
            self.remote = McpRemote().from_dict(m.get('remote'))
        if m.get('local') is not None:
            self.local = McpLocal().from_dict(m.get('local'))
        return self
