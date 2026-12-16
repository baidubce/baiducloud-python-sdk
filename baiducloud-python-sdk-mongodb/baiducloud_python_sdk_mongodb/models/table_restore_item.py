"""
TableRestoreItem information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_mongodb.models.sub_object_item import SubObjectItem


class TableRestoreItem(AbstractModel):
    """
    TableRestoreItem
    """

    def __init__(self, type=None, name=None, new_name=None, sub_objects=None):
        """
        Initialize TableRestoreItem instance.

        :param type: 对象类型，固定为 **database**。
        :type type: str (optional)

        :param name: 数据库名称。
        :type name: str (optional)

        :param new_name: 恢复后的数据库名称。
        :type new_name: str (optional)

        :param sub_objects: 数据库包含的集合列表。为空时表示恢复整个数据库。
        :type sub_objects: List[SubObjectItem] (optional)
        """
        super().__init__()
        self.type = type
        self.name = name
        self.new_name = new_name
        self.sub_objects = sub_objects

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
        if self.sub_objects is not None:
            result['subObjects'] = [i.to_dict() for i in self.sub_objects]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TableRestoreItem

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
        if m.get('subObjects') is not None:
            self.sub_objects = [SubObjectItem().from_dict(i) for i in m.get('subObjects')]
        return self
