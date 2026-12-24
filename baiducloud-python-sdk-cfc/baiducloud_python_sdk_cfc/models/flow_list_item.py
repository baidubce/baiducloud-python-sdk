"""
FlowListItem information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class FlowListItem(AbstractModel):
    """
    FlowListItem
    """

    def __init__(
        self, created_time=None, definition=None, description=None, last_modified_time=None, name=None, type=None
    ):
        """
        Initialize FlowListItem instance.

        :param created_time: 工作流创建时间，ISO-8601 格式
        :type created_time: str (optional)

        :param definition: 工作流定义 YAML 字符串
        :type definition: str (optional)

        :param description: 工作流描述
        :type description: str (optional)

        :param last_modified_time: 最后修改时间，ISO-8601 格式
        :type last_modified_time: str (optional)

        :param name: 工作流名称
        :type name: str (optional)

        :param type: 工作流类型，当前为 FDL
        :type type: str (optional)
        """
        super().__init__()
        self.created_time = created_time
        self.definition = definition
        self.description = description
        self.last_modified_time = last_modified_time
        self.name = name
        self.type = type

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
        if self.created_time is not None:
            result['createdTime'] = self.created_time
        if self.definition is not None:
            result['definition'] = self.definition
        if self.description is not None:
            result['description'] = self.description
        if self.last_modified_time is not None:
            result['lastModifiedTime'] = self.last_modified_time
        if self.name is not None:
            result['name'] = self.name
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: FlowListItem

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('createdTime') is not None:
            self.created_time = m.get('createdTime')
        if m.get('definition') is not None:
            self.definition = m.get('definition')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('lastModifiedTime') is not None:
            self.last_modified_time = m.get('lastModifiedTime')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self
