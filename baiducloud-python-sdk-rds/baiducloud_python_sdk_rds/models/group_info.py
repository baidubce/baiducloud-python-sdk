"""
GroupInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_rds.models.group_member import GroupMember

from baiducloud_python_sdk_rds.models.group_member import GroupMember


class GroupInfo(AbstractModel):
    """
    GroupInfo
    """

    def __init__(self, group_id=None, name=None, count=None, leader=None, followers=None):
        """
        Initialize GroupInfo instance.

        :param group_id: 实例组Id
        :type group_id: str (optional)

        :param name: 实例名称
        :type name: str (optional)

        :param count: 主实例数量
        :type count: int (optional)

        :param leader: leader attribute
        :type leader: GroupMember (optional)

        :param followers: 从角色
        :type followers: List[GroupMember] (optional)
        """
        super().__init__()
        self.group_id = group_id
        self.name = name
        self.count = count
        self.leader = leader
        self.followers = followers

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
        if self.group_id is not None:
            result['groupId'] = self.group_id
        if self.name is not None:
            result['name'] = self.name
        if self.count is not None:
            result['count'] = self.count
        if self.leader is not None:
            result['leader'] = self.leader.to_dict()
        if self.followers is not None:
            result['followers'] = [i.to_dict() for i in self.followers]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GroupInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('groupId') is not None:
            self.group_id = m.get('groupId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('count') is not None:
            self.count = m.get('count')
        if m.get('leader') is not None:
            self.leader = GroupMember().from_dict(m.get('leader'))
        if m.get('followers') is not None:
            self.followers = [GroupMember().from_dict(i) for i in m.get('followers')]
        return self
