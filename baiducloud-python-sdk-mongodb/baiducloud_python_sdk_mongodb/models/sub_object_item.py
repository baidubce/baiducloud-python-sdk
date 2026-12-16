"""
SubObjectItem information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SubObjectItem(AbstractModel):
    """
    SubObjectItem
    """

    def __init__(self, type=None, name=None, new_name=None):
        """
        Initialize SubObjectItem instance.

        :param type: 对象类型，固定为 **table**。
        :type type: str (optional)

        :param name: 集合名称。
        :type name: str (optional)

        :param new_name: 恢复后的集合名称。
        :type new_name: str (optional)
        """
        super().__init__()
        self.type = type
        self.name = name
        self.new_name = new_name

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
        if self.type is not None:
            result['type'] = self.type
        if self.name is not None:
            result['name'] = self.name
        if self.new_name is not None:
            result['newName'] = self.new_name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SubObjectItem

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('newName') is not None:
            self.new_name = m.get('newName')
        return self
