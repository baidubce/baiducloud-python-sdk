"""
McpRemoteResp information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_agentworks.models.mcp_kv_resp import McpKVResp


class McpRemoteResp(AbstractModel):
    """
    McpRemoteResp
    """

    def __init__(self, url=None, headers=None):
        """
        Initialize McpRemoteResp instance.

        :param url: 远程 MCP 服务地址。
        :type url: str (optional)

        :param headers: 请求头列表，结构见 McpKVResp。
        :type headers: List[McpKVResp] (optional)
        """
        super().__init__()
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
        :rtype: McpRemoteResp

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('url') is not None:
            self.url = m.get('url')
        if m.get('headers') is not None:
            self.headers = [McpKVResp().from_dict(i) for i in m.get('headers')]
        return self
