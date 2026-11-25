"""
Request entity for MinorVersionPreCheckRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class MinorVersionPreCheckRequest(AbstractModel):
    """
    Request entity for MinorVersionPreCheckRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, leader_id, follower_id):
        """
        Initialize MinorVersionPreCheckRequest request entity.

        :param leader_id: 主地域的主实例ID
        :type leader_id: str (required)

        :param follower_id: 从地域的主实例ID
        :type follower_id: str (required)
        """
        super().__init__()
        self.leader_id = leader_id
        self.follower_id = follower_id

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
        if self.follower_id is not None:
            result['followerId'] = self.follower_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MinorVersionPreCheckRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('leaderId') is not None:
            self.leader_id = m.get('leaderId')
        if m.get('followerId') is not None:
            self.follower_id = m.get('followerId')
        return self
