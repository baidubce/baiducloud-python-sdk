"""
Request entity for ForceSwitchingOfHotActiveInstanceGroupsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ForceSwitchingOfHotActiveInstanceGroupsRequest(AbstractModel):
    """
    Request entity for ForceSwitchingOfHotActiveInstanceGroupsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, group_id, leader_id, force=None, max_behind=None):
        """
        Initialize ForceSwitchingOfHotActiveInstanceGroupsRequest request entity.

        :param group_id: group_id parameter
        :type group_id: str (required)

        :param leader_id: 实例组中要切换为主角色的实例ID
        :type leader_id: str (required)

        :param force: 0 - 非故障（非故障状态时使用）1 - 故障
        :type force: int (optional)

        :param max_behind: max_behind parameter
        :type max_behind: int (optional)
        """
        super().__init__()
        self.group_id = group_id
        self.leader_id = leader_id
        self.force = force
        self.max_behind = max_behind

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
        if self.force is not None:
            result['force'] = self.force
        if self.max_behind is not None:
            result['maxBehind'] = self.max_behind
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ForceSwitchingOfHotActiveInstanceGroupsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('groupId') is not None:
            self.group_id = m.get('groupId')
        if m.get('leaderId') is not None:
            self.leader_id = m.get('leaderId')
        if m.get('force') is not None:
            self.force = m.get('force')
        if m.get('maxBehind') is not None:
            self.max_behind = m.get('maxBehind')
        return self
