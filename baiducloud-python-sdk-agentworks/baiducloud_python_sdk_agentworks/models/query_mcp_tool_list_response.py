"""
Request entity for QueryMcpToolListResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_agentworks.models.tool_def import ToolDef


class QueryMcpToolListResponse(BceResponse):
    """
    QueryMcpToolListResponse
    """

    def __init__(self, source=None, tools=None):
        """
        Initialize QueryMcpToolListResponse response.

        :param source: REMOTE 表示实时拉取成功；UNAVAILABLE 表示本地命令需在会话沙箱中运行，无法预先获取。
        :type source: str (optional)

        :param tools: 工具定义列表。
        :type tools: List[ToolDef] (optional)
        """
        super().__init__()
        self.source = source
        self.tools = tools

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
        if self.source is not None:
            result['source'] = self.source
        if self.tools is not None:
            result['tools'] = [i.to_dict() for i in self.tools]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryMcpToolListResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('tools') is not None:
            self.tools = [ToolDef().from_dict(i) for i in m.get('tools')]
        return self
