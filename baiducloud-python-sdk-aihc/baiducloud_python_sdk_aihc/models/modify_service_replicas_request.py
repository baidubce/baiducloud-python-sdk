"""
Request entity for ModifyServiceReplicasRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ModifyServiceReplicasRequest(AbstractModel):
    """
    Request entity for ModifyServiceReplicasRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, service_id, instance_count):
        """
        Initialize ModifyServiceReplicasRequest request entity.

        :param service_id: service_id parameter
        :type service_id: str (required)

        :param instance_count: instance_count parameter
        :type instance_count: int (required)
        """
        super().__init__()
        self.service_id = service_id
        self.instance_count = instance_count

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ModifyServiceReplicasRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('instanceCount') is not None:
            self.instance_count = m.get('instanceCount')
        return self
