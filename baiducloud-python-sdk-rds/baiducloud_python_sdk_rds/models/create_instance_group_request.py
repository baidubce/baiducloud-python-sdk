"""
Request entity for CreateInstanceGroupRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateInstanceGroupRequest(AbstractModel):
    """
    Request entity for CreateInstanceGroupRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, leader_id):
        """
        Initialize CreateInstanceGroupRequest request entity.

        :param name: 实例组名称
        :type name: str (required)

        :param leader_id: 实例ID
        :type leader_id: str (required)
        """
        super().__init__()
        self.name = name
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
        if self.name is not None:
            result['name'] = self.name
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
        :rtype: CreateInstanceGroupRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('leaderId') is not None:
            self.leader_id = m.get('leaderId')
        return self
