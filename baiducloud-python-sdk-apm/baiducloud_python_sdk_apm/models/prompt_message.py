"""
PromptMessage information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PromptMessage(AbstractModel):
    """
    PromptMessage
    """

    def __init__(self, role=None, content=None):
        """
        Initialize PromptMessage instance.

        :param role: 消息角色，例如 system 或 user。
        :type role: str (optional)

        :param content: 消息正文，使用 {{input}} 引用记录输入。
        :type content: str (optional)
        """
        super().__init__()
        self.role = role
        self.content = content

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
        if self.role is not None:
            result['role'] = self.role
        if self.content is not None:
            result['content'] = self.content
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PromptMessage

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('role') is not None:
            self.role = m.get('role')
        if m.get('content') is not None:
            self.content = m.get('content')
        return self
