"""
HPASOption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class HPASOption(AbstractModel):
    """
    HPASOption
    """

    def __init__(self, app_type=None, app_performance_level=None, name=None, description=None):
        """
        Initialize HPASOption instance.

        :param app_type: 应用类型
        :type app_type: str (optional)

        :param app_performance_level: 应用性能等级
        :type app_performance_level: str (optional)

        :param name: 名称
        :type name: str (optional)

        :param description: 描述
        :type description: str (optional)
        """
        super().__init__()
        self.app_type = app_type
        self.app_performance_level = app_performance_level
        self.name = name
        self.description = description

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
        if self.app_type is not None:
            result['appType'] = self.app_type
        if self.app_performance_level is not None:
            result['appPerformanceLevel'] = self.app_performance_level
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: HPASOption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('appType') is not None:
            self.app_type = m.get('appType')
        if m.get('appPerformanceLevel') is not None:
            self.app_performance_level = m.get('appPerformanceLevel')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        return self
