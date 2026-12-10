"""
Request entity for ListDiagnosisRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListDiagnosisRequest(AbstractModel):
    """
    Request entity for ListDiagnosisRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, marker=None, max_keys=None, resource_type=None, diagnosis_instance_status=None):
        """
        Initialize ListDiagnosisRequest request entity.

        :param marker: marker parameter
        :type marker: str (optional)

        :param max_keys: max_keys parameter
        :type max_keys: int (optional)

        :param resource_type: resource_type parameter
        :type resource_type: str (optional)

        :param diagnosis_instance_status: diagnosis_instance_status parameter
        :type diagnosis_instance_status: str (optional)
        """
        super().__init__()
        self.marker = marker
        self.max_keys = max_keys
        self.resource_type = resource_type
        self.diagnosis_instance_status = diagnosis_instance_status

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
        :rtype: ListDiagnosisRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('maxKeys') is not None:
            self.max_keys = m.get('maxKeys')
        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')
        if m.get('diagnosisInstanceStatus') is not None:
            self.diagnosis_instance_status = m.get('diagnosisInstanceStatus')
        return self
