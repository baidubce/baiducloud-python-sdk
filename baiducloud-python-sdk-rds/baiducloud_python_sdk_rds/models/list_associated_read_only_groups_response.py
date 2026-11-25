"""
Request entity for ListAssociatedReadOnlyGroupsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_rds.models.ro_group import RoGroup


class ListAssociatedReadOnlyGroupsResponse(BceResponse):
    """
    ListAssociatedReadOnlyGroupsResponse
    """

    def __init__(self, ro_group_list=None):
        """
        Initialize ListAssociatedReadOnlyGroupsResponse response.

        :param ro_group_list: 只读组列表
        :type ro_group_list: List[RoGroup] (optional)
        """
        super().__init__()
        self.ro_group_list = ro_group_list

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
        if self.ro_group_list is not None:
            result['roGroupList'] = [i.to_dict() for i in self.ro_group_list]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListAssociatedReadOnlyGroupsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('roGroupList') is not None:
            self.ro_group_list = [RoGroup().from_dict(i) for i in m.get('roGroupList')]
        return self
