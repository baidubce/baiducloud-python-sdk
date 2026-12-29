"""
IAMRole information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class IAMRole(AbstractModel):
    """
    IAMRole
    """

    def __init__(self, role_name=None, role_id=None):
        """
        Initialize IAMRole instance.

        :param role_name: IAM 角色名称
        :type role_name: str (optional)

        :param role_id: IAM 角色 ID
        :type role_id: str (optional)
        """
        super().__init__()
        self.role_name = role_name
        self.role_id = role_id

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
        if self.role_name is not None:
            result['roleName'] = self.role_name
        if self.role_id is not None:
            result['roleID'] = self.role_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: IAMRole

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('roleName') is not None:
            self.role_name = m.get('roleName')
        if m.get('roleID') is not None:
            self.role_id = m.get('roleID')
        return self
