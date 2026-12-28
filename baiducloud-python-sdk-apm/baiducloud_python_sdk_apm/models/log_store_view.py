"""
LogStoreView information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class LogStoreView(AbstractModel):
    """
    LogStoreView
    """

    def __init__(self, project=None, name=None):
        """
        Initialize LogStoreView instance.

        :param project: 日志项目名。
        :type project: str (optional)

        :param name: 日志集名称。
        :type name: str (optional)
        """
        super().__init__()
        self.project = project
        self.name = name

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
        if self.project is not None:
            result['project'] = self.project
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: LogStoreView

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('project') is not None:
            self.project = m.get('project')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self
