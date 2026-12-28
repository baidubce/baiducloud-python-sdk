"""
AgentApiHeader information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AgentApiHeader(AbstractModel):
    """
    AgentApiHeader
    """

    def __init__(self, key=None, value=None):
        """
        Initialize AgentApiHeader instance.

        :param key: 合法的 HTTP 头域名，例如 Accept。
        :type key: str (optional)

        :param value: 对应的 HTTP 头域值，例如 application/json。
        :type value: str (optional)
        """
        super().__init__()
        self.key = key
        self.value = value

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
        if self.key is not None:
            result['key'] = self.key
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AgentApiHeader

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self
