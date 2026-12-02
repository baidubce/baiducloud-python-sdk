"""
RenamePair information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class RenamePair(AbstractModel):
    """
    RenamePair
    """

    def __init__(self, origin=None, destination=None):
        """
        Initialize RenamePair instance.

        :param origin: 原字段名。样例中不存在该字段时预览失败
        :type origin: str (optional)

        :param destination: 重命名后的字段名
        :type destination: str (optional)
        """
        super().__init__()
        self.origin = origin
        self.destination = destination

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
        if self.origin is not None:
            result['origin'] = self.origin
        if self.destination is not None:
            result['destination'] = self.destination
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RenamePair

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('origin') is not None:
            self.origin = m.get('origin')
        if m.get('destination') is not None:
            self.destination = m.get('destination')
        return self
