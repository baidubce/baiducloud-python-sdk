"""
User information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_mongodb.models.role_info import RoleInfo


class User(AbstractModel):
    """
    User
    """

    def __init__(self, name=None, description=None, roles=None):
        """
        Initialize User instance.

        :param name: 用户名称
        :type name: str (optional)

        :param description: 用户备注信息
        :type description: str (optional)

        :param roles: 用户权限列表
        :type roles: List[RoleInfo] (optional)
        """
        super().__init__()
        self.name = name
        self.description = description
        self.roles = roles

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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.roles is not None:
            result['roles'] = [i.to_dict() for i in self.roles]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: User

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('roles') is not None:
            self.roles = [RoleInfo().from_dict(i) for i in m.get('roles')]
        return self
