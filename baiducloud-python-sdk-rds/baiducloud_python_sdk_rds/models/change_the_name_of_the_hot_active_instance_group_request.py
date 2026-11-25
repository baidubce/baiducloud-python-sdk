"""
Request entity for ChangeTheNameOfTheHotActiveInstanceGroupRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ChangeTheNameOfTheHotActiveInstanceGroupRequest(AbstractModel):
    """
    Request entity for ChangeTheNameOfTheHotActiveInstanceGroupRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, group_id, name):
        """
        Initialize ChangeTheNameOfTheHotActiveInstanceGroupRequest request entity.

        :param group_id: group_id parameter
        :type group_id: str (required)

        :param name: yhgroup\\_7788
        :type name: str (required)
        """
        super().__init__()
        self.group_id = group_id
        self.name = name

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ChangeTheNameOfTheHotActiveInstanceGroupRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('groupId') is not None:
            self.group_id = m.get('groupId')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self
