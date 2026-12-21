"""
MessageResp information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_agentworks.models.usage import Usage


class MessageResp(AbstractModel):
    """
    MessageResp
    """

    def __init__(
        self,
        message_id=None,
        turn_id=None,
        kind=None,
        content=None,
        tool_name=None,
        tool_call_id=None,
        tool_input=None,
        status=None,
        truncated=None,
        content_bytes=None,
        usage=None,
        occurred_at=None,
    ):
        """
        Initialize MessageResp instance.

        :param message_id: 记录 ID。
        :type message_id: str (optional)

        :param turn_id: 所属轮次 ID，同一轮记录共用。
        :type turn_id: str (optional)

        :param kind: 记录类型：user、text、reasoning、tool_call、turn_end。
        :type kind: str (optional)

        :param content: 内容。列表接口中 truncated 为 true 时只是预览。
        :type content: str (optional)

        :param tool_name: 工具名，仅 tool_call 返回。
        :type tool_name: str (optional)

        :param tool_call_id: 工具调用 ID，仅 tool_call 返回。
        :type tool_call_id: str (optional)

        :param tool_input: 工具参数 JSON 字符串，仅 tool_call 返回。
        :type tool_input: str (optional)

        :param status: status attribute
        :type status: str (optional)

        :param truncated: true 表示内容被截断，完整内容用「查询单条聊天记录」获取。
        :type truncated: bool (optional)

        :param content_bytes: 完整内容的字节数。
        :type content_bytes: int (optional)

        :param usage: usage attribute
        :type usage: Usage (optional)

        :param occurred_at: 发生时间，RFC3339 UTC。
        :type occurred_at: str (optional)
        """
        super().__init__()
        self.message_id = message_id
        self.turn_id = turn_id
        self.kind = kind
        self.content = content
        self.tool_name = tool_name
        self.tool_call_id = tool_call_id
        self.tool_input = tool_input
        self.status = status
        self.truncated = truncated
        self.content_bytes = content_bytes
        self.usage = usage
        self.occurred_at = occurred_at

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
        if self.message_id is not None:
            result['messageId'] = self.message_id
        if self.turn_id is not None:
            result['turnId'] = self.turn_id
        if self.kind is not None:
            result['kind'] = self.kind
        if self.content is not None:
            result['content'] = self.content
        if self.tool_name is not None:
            result['toolName'] = self.tool_name
        if self.tool_call_id is not None:
            result['toolCallId'] = self.tool_call_id
        if self.tool_input is not None:
            result['toolInput'] = self.tool_input
        if self.status is not None:
            result['status'] = self.status
        if self.truncated is not None:
            result['truncated'] = self.truncated
        if self.content_bytes is not None:
            result['contentBytes'] = self.content_bytes
        if self.usage is not None:
            result['usage'] = self.usage.to_dict()
        if self.occurred_at is not None:
            result['occurredAt'] = self.occurred_at
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MessageResp

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('messageId') is not None:
            self.message_id = m.get('messageId')
        if m.get('turnId') is not None:
            self.turn_id = m.get('turnId')
        if m.get('kind') is not None:
            self.kind = m.get('kind')
        if m.get('content') is not None:
            self.content = m.get('content')
        if m.get('toolName') is not None:
            self.tool_name = m.get('toolName')
        if m.get('toolCallId') is not None:
            self.tool_call_id = m.get('toolCallId')
        if m.get('toolInput') is not None:
            self.tool_input = m.get('toolInput')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('truncated') is not None:
            self.truncated = m.get('truncated')
        if m.get('contentBytes') is not None:
            self.content_bytes = m.get('contentBytes')
        if m.get('usage') is not None:
            self.usage = Usage().from_dict(m.get('usage'))
        if m.get('occurredAt') is not None:
            self.occurred_at = m.get('occurredAt')
        return self
