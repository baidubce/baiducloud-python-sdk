"""
CanaryStrategyConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CanaryStrategyConf(AbstractModel):
    """
    CanaryStrategyConf
    """

    def __init__(self, max_surge=None, max_unavailable=None):
        """
        Initialize CanaryStrategyConf instance.

        :param max_surge: max_surge attribute
        :type max_surge: int (optional)

        :param max_unavailable: max_unavailable attribute
        :type max_unavailable: int (optional)
        """
        super().__init__()
        self.max_surge = max_surge
        self.max_unavailable = max_unavailable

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
        if self.max_surge is not None:
            result['maxSurge'] = self.max_surge
        if self.max_unavailable is not None:
            result['maxUnavailable'] = self.max_unavailable
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CanaryStrategyConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('maxSurge') is not None:
            self.max_surge = m.get('maxSurge')
        if m.get('maxUnavailable') is not None:
            self.max_unavailable = m.get('maxUnavailable')
        return self
