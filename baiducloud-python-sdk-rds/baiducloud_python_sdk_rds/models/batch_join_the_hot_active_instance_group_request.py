"""
Request entity for BatchJoinTheHotActiveInstanceGroupRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class BatchJoinTheHotActiveInstanceGroupRequest(AbstractModel):
    """
    Request entity for BatchJoinTheHotActiveInstanceGroupRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, leader_id, follower_ids, name):
        """
        Initialize BatchJoinTheHotActiveInstanceGroupRequest request entity.

        :param leader_id: 主实例ID
        :type leader_id: str (required)

        :param follower_ids: 从实例数组
        :type follower_ids: List[str] (required)

        :param name: 热活实例组名称
        :type name: str (required)
        """
        super().__init__()
        self.leader_id = leader_id
        self.follower_ids = follower_ids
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
        if self.leader_id is not None:
            result['leaderId'] = self.leader_id
        if self.follower_ids is not None:
            result['followerIds'] = self.follower_ids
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
        :rtype: BatchJoinTheHotActiveInstanceGroupRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('leaderId') is not None:
            self.leader_id = m.get('leaderId')
        if m.get('followerIds') is not None:
            self.follower_ids = m.get('followerIds')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self
