"""
McpKVResp information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class McpKVResp(AbstractModel):
    """
    McpKVResp
    """

    def __init__(self, name=None, masked=None):
        """
        Initialize McpKVResp instance.

        :param name: 键名。
        :type name: str (optional)

        :param masked: 脱敏后的值，真实值不返回。
        :type masked: str (optional)
        """
        super().__init__()
        self.name = name
        self.masked = masked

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
        if self.name is not None:
            result['name'] = self.name
        if self.masked is not None:
            result['masked'] = self.masked
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: McpKVResp

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('masked') is not None:
            self.masked = m.get('masked')
        return self
