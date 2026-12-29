"""
UpdateInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateInfo(AbstractModel):
    """
    UpdateInfo
    """

    def __init__(self, allow_update=None, message=None):
        """
        Initialize UpdateInfo instance.

        :param allow_update:
        :type allow_update: bool (optional)

        :param message:
        :type message: str (optional)
        """
        super().__init__()
        self.allow_update = allow_update
        self.message = message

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
        if self.allow_update is not None:
            result['allowUpdate'] = self.allow_update
        if self.message is not None:
            result['message'] = self.message
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('allowUpdate') is not None:
            self.allow_update = m.get('allowUpdate')
        if m.get('message') is not None:
            self.message = m.get('message')
        return self
