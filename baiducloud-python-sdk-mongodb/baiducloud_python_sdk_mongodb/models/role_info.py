"""
RoleInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class RoleInfo(AbstractModel):
    """
    RoleInfo
    """

    def __init__(self, db_name=None, role=None):
        """
        Initialize RoleInfo instance.

        :param db_name: 数据库名称
        :type db_name: str (optional)

        :param role: 此用户在该数据库的权限。取值范围：[read,readWrite]
        :type role: str (optional)
        """
        super().__init__()
        self.db_name = db_name
        self.role = role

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
        if self.db_name is not None:
            result['dbName'] = self.db_name
        if self.role is not None:
            result['role'] = self.role
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RoleInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbName') is not None:
            self.db_name = m.get('dbName')
        if m.get('role') is not None:
            self.role = m.get('role')
        return self
