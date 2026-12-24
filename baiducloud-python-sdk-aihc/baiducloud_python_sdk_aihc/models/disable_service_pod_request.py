"""
Request entity for DisableServicePodRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DisableServicePodRequest(AbstractModel):
    """
    Request entity for DisableServicePodRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, service_id, instance_id, block):
        """
        Initialize DisableServicePodRequest request entity.

        :param service_id: service_id parameter
        :type service_id: str (required)

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param block: block parameter
        :type block: bool (required)
        """
        super().__init__()
        self.service_id = service_id
        self.instance_id = instance_id
        self.block = block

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
        :rtype: DisableServicePodRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('block') is not None:
            self.block = m.get('block')
        return self
