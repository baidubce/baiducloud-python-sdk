"""
MemberMode information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class MemberMode(AbstractModel):
    """
    MemberMode
    """

    def __init__(self, subnet_id=None, role=None):
        """
        Initialize MemberMode instance.

        :param subnet_id: 子网短id
        :type subnet_id: str (optional)

        :param role: 角色
        :type role: str (optional)
        """
        super().__init__()
        self.subnet_id = subnet_id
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
        if self.subnet_id is not None:
            result['subnetId'] = self.subnet_id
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
        :rtype: MemberMode

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('subnetId') is not None:
            self.subnet_id = m.get('subnetId')
        if m.get('role') is not None:
            self.role = m.get('role')
        return self
