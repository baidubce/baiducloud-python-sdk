"""
Request entity for CreateUserRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_mongodb.models.role_info import RoleInfo


class CreateUserRequest(AbstractModel):
    """
    Request entity for CreateUserRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, name, password, roles, description=None):
        """
        Initialize CreateUserRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param name: 用户名称
        :type name: str (required)

        :param password: password parameter
        :type password: str (required)

        :param description: 用户备注信息
        :type description: str (optional)

        :param roles: 用户权限列表
        :type roles: List[RoleInfo] (required)
        """
        super().__init__()
        self.instance_id = instance_id
        self.name = name
        self.password = password
        self.description = description
        self.roles = roles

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
        if self.password is not None:
            result['password'] = self.password
        if self.description is not None:
            result['description'] = self.description
        if self.roles is not None:
            result['roles'] = [i.to_dict() for i in self.roles]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateUserRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('password') is not None:
            self.password = m.get('password')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('roles') is not None:
            self.roles = [RoleInfo().from_dict(i) for i in m.get('roles')]
        return self
