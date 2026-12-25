"""
ConflictVPCRoute information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.route_rule import RouteRule


class ConflictVPCRoute(AbstractModel):
    """
    ConflictVPCRoute
    """

    def __init__(self, route_rule=None):
        """
        Initialize ConflictVPCRoute instance.

        :param route_rule: route_rule attribute
        :type route_rule: RouteRule (optional)
        """
        super().__init__()
        self.route_rule = route_rule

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
        if self.route_rule is not None:
            result['routeRule'] = self.route_rule.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ConflictVPCRoute

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('routeRule') is not None:
            self.route_rule = RouteRule().from_dict(m.get('routeRule'))
        return self
