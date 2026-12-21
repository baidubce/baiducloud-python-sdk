"""
McpRemote information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_agentworks.models.key_value import KeyValue


class McpRemote(AbstractModel):
    """
    McpRemote
    """

    def __init__(self, transport=None, url=None, headers=None):
        """
        Initialize McpRemote instance.

        :param transport: STREAMABLE_HTTP 或 SSE。
        :type transport: str (optional)

        :param url: 远程 MCP 服务地址。
        :type url: str (optional)

        :param headers: 请求头列表，结构见 KeyValue。值加密存储，只返回脱敏值。
        :type headers: List[KeyValue] (optional)
        """
        super().__init__()
        self.transport = transport
        self.url = url
        self.headers = headers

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
        if self.transport is not None:
            result['transport'] = self.transport
        if self.url is not None:
            result['url'] = self.url
        if self.headers is not None:
            result['headers'] = [i.to_dict() for i in self.headers]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: McpRemote

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('transport') is not None:
            self.transport = m.get('transport')
        if m.get('url') is not None:
            self.url = m.get('url')
        if m.get('headers') is not None:
            self.headers = [KeyValue().from_dict(i) for i in m.get('headers')]
        return self
