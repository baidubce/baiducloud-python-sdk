"""
Request entity for ListHistoryDiagnosisRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListHistoryDiagnosisRequest(AbstractModel):
    """
    Request entity for ListHistoryDiagnosisRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, resource_instance_id, marker=None, max_keys=None):
        """
        Initialize ListHistoryDiagnosisRequest request entity.

        :param resource_instance_id: resource_instance_id parameter
        :type resource_instance_id: str (required)

        :param marker: marker parameter
        :type marker: str (optional)

        :param max_keys: max_keys parameter
        :type max_keys: int (optional)
        """
        super().__init__()
        self.resource_instance_id = resource_instance_id
        self.marker = marker
        self.max_keys = max_keys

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
        :rtype: ListHistoryDiagnosisRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('resourceInstanceId') is not None:
            self.resource_instance_id = m.get('resourceInstanceId')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('maxKeys') is not None:
            self.max_keys = m.get('maxKeys')
        return self
