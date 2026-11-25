"""
Request entity for InstanceGroupDetailsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_rds.models.group import Group


class InstanceGroupDetailsResponse(BceResponse):
    """
    InstanceGroupDetailsResponse
    """

    def __init__(self, group=None):
        """
        Initialize InstanceGroupDetailsResponse response.

        :param group: group field
        :type group: Group (optional)
        """
        super().__init__()
        self.group = group

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.group is not None:
            result['group'] = self.group.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstanceGroupDetailsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('group') is not None:
            self.group = Group().from_dict(m.get('group'))
        return self
