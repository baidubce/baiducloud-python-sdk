"""
Request entity for SubscribeSessionEventsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_agentworks.models.usage import Usage


class SubscribeSessionEventsResponse(BceResponse):
    """
    SubscribeSessionEventsResponse
    """

    def __init__(
        self,
        id=None,
        object=None,
        created=None,
        model=None,
        choices=None,
        choices_index=None,
        choices_delta=None,
        choices_delta_role=None,
        choices_delta_reasoning_content=None,
        choices_delta_content=None,
        choices_finish_reason=None,
        usage=None,
    ):
        """
        Initialize SubscribeSessionEventsResponse response.

        :param id: 本轮响应 ID，形如 chatcmpl-&lt;hex&gt;，一轮内固定。
        :type id: str (optional)

        :param object: 恒为 chat.completion.chunk。
        :type object: str (optional)

        :param created: Unix 秒级时间戳，一轮内固定。
        :type created: int (optional)

        :param model: 模型名，前几帧可能为空，以最后见到的非空值为准。
        :type model: str (optional)

        :param choices: 恒为 1 个元素。
        :type choices: List[object] (optional)

        :param choices_index: 恒为 0。
        :type choices_index: int (optional)

        :param choices_delta: 本帧增量，末帧为 { }。
        :type choices_delta: object (optional)

        :param choices_delta_role: 仅首帧出现，值为 assistant。
        :type choices_delta_role: str (optional)

        :param choices_delta_reasoning_content: 思考过程的增量片段，仅思考型模型有。
        :type choices_delta_reasoning_content: str (optional)

        :param choices_delta_content: 最终回答的增量片段。
        :type choices_delta_content: str (optional)

        :param choices_finish_reason: 中间帧为 null，正常末帧为 stop。
        :type choices_finish_reason: str (optional)

        :param usage: usage field
        :type usage: Usage (optional)
        """
        super().__init__()
        self.id = id
        self.object = object
        self.created = created
        self.model = model
        self.choices = choices
        self.choices_index = choices_index
        self.choices_delta = choices_delta
        self.choices_delta_role = choices_delta_role
        self.choices_delta_reasoning_content = choices_delta_reasoning_content
        self.choices_delta_content = choices_delta_content
        self.choices_finish_reason = choices_finish_reason
        self.usage = usage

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
        if self.id is not None:
            result['id'] = self.id
        if self.object is not None:
            result['object'] = self.object
        if self.created is not None:
            result['created'] = self.created
        if self.model is not None:
            result['model'] = self.model
        if self.choices is not None:
            result['choices'] = self.choices
        if self.choices_index is not None:
            result['choices[].index'] = self.choices_index
        if self.choices_delta is not None:
            result['choices[].delta'] = self.choices_delta
        if self.choices_delta_role is not None:
            result['choices[].delta.role'] = self.choices_delta_role
        if self.choices_delta_reasoning_content is not None:
            result['choices[].delta.reasoning_content'] = self.choices_delta_reasoning_content
        if self.choices_delta_content is not None:
            result['choices[].delta.content'] = self.choices_delta_content
        if self.choices_finish_reason is not None:
            result['choices[].finish_reason'] = self.choices_finish_reason
        if self.usage is not None:
            result['usage'] = self.usage.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SubscribeSessionEventsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('object') is not None:
            self.object = m.get('object')
        if m.get('created') is not None:
            self.created = m.get('created')
        if m.get('model') is not None:
            self.model = m.get('model')
        if m.get('choices') is not None:
            self.choices = m.get('choices')
        if m.get('choices[].index') is not None:
            self.choices_index = m.get('choices[].index')
        if m.get('choices[].delta') is not None:
            self.choices_delta = m.get('choices[].delta')
        if m.get('choices[].delta.role') is not None:
            self.choices_delta_role = m.get('choices[].delta.role')
        if m.get('choices[].delta.reasoning_content') is not None:
            self.choices_delta_reasoning_content = m.get('choices[].delta.reasoning_content')
        if m.get('choices[].delta.content') is not None:
            self.choices_delta_content = m.get('choices[].delta.content')
        if m.get('choices[].finish_reason') is not None:
            self.choices_finish_reason = m.get('choices[].finish_reason')
        if m.get('usage') is not None:
            self.usage = Usage().from_dict(m.get('usage'))
        return self
