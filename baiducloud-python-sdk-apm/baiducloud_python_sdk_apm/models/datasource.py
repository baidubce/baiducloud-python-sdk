"""
Datasource information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Datasource(AbstractModel):
    """
    Datasource
    """

    def __init__(self, services=None, filter=None):
        """
        Initialize Datasource instance.

        :param services: 整体替换。不传或[]表示不限制应用。
        :type services: List[str] (optional)

        :param filter: 整体替换。不传或空字符串表示不过滤。
        :type filter: str (optional)
        """
        super().__init__()
        self.services = services
        self.filter = filter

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
        if self.services is not None:
            result['services'] = self.services
        if self.filter is not None:
            result['filter'] = self.filter
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Datasource

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('services') is not None:
            self.services = m.get('services')
        if m.get('filter') is not None:
            self.filter = m.get('filter')
        return self
