"""
Request entity for ChangeOfMainRoleRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ChangeOfMainRoleRequest(AbstractModel):
    """
    Request entity for ChangeOfMainRoleRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, group_id, leader_id):
        """
        Initialize ChangeOfMainRoleRequest request entity.

        :param group_id: group_id parameter
        :type group_id: str (required)

        :param leader_id: 主角色ID
        :type leader_id: str (required)
        """
        super().__init__()
        self.group_id = group_id
        self.leader_id = leader_id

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
        if self.leader_id is not None:
            result['leaderId'] = self.leader_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ChangeOfMainRoleRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('groupId') is not None:
            self.group_id = m.get('groupId')
        if m.get('leaderId') is not None:
            self.leader_id = m.get('leaderId')
        return self
