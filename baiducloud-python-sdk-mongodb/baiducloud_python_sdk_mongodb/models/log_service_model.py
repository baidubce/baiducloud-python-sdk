"""
LogServiceModel information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class LogServiceModel(AbstractModel):
    """
    LogServiceModel
    """

    def __init__(self, type=None, status=None):
        """
        Initialize LogServiceModel instance.

        :param type:
        :type type: str (optional)

        :param status:
        :type status: str (optional)
        """
        super().__init__()
        self.type = type
        self.status = status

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
        if self.status is not None:
            result['status'] = self.status
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: LogServiceModel

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('status') is not None:
            self.status = m.get('status')
        return self
