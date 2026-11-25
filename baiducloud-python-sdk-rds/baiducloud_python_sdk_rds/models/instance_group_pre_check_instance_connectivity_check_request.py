"""
Request entity for InstanceGroupPreCheckInstanceConnectivityCheckRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InstanceGroupPreCheckInstanceConnectivityCheckRequest(AbstractModel):
    """
    Request entity for InstanceGroupPreCheckInstanceConnectivityCheckRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, source_id, target_id):
        """
        Initialize InstanceGroupPreCheckInstanceConnectivityCheckRequest request entity.

        :param source_id: 源实例ID(要加入实例组的实例ID)
        :type source_id: str (required)

        :param target_id: 目标实例ID(实例组的主角色实例ID)
        :type target_id: str (required)
        """
        super().__init__()
        self.source_id = source_id
        self.target_id = target_id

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
        if self.source_id is not None:
            result['sourceId'] = self.source_id
        if self.target_id is not None:
            result['targetId'] = self.target_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstanceGroupPreCheckInstanceConnectivityCheckRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')
        if m.get('targetId') is not None:
            self.target_id = m.get('targetId')
        return self
