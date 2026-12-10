"""
Request entity for CreateDiagnoseResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CreateDiagnoseResponse(BceResponse):
    """
    CreateDiagnoseResponse
    """

    def __init__(self, diagnosis_instance_id=None):
        """
        Initialize CreateDiagnoseResponse response.

        :param diagnosis_instance_id: 创建的诊断实例ID
        :type diagnosis_instance_id: str (optional)
        """
        super().__init__()
        self.diagnosis_instance_id = diagnosis_instance_id

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.diagnosis_instance_id is not None:
            result['diagnosisInstanceId'] = self.diagnosis_instance_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateDiagnoseResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('diagnosisInstanceId') is not None:
            self.diagnosis_instance_id = m.get('diagnosisInstanceId')
        return self
