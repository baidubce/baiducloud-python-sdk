"""
HistoryDiagnosis information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class HistoryDiagnosis(AbstractModel):
    """
    HistoryDiagnosis
    """

    def __init__(
        self,
        diagnosis_instance_id=None,
        diagnosis_instance_status=None,
        diagnosis_instance_result=None,
        diagnosis_time=None,
    ):
        """
        Initialize HistoryDiagnosis instance.

        :param diagnosis_instance_id: 诊断记录ID
        :type diagnosis_instance_id: str (optional)

        :param diagnosis_instance_status: diagnosis_instance_status attribute
        :type diagnosis_instance_status: str (optional)

        :param diagnosis_instance_result: 诊断结果，取值范围：normal（正常）、warning（告警）、critical（严重）
        :type diagnosis_instance_result: str (optional)

        :param diagnosis_time: 诊断时间，UTC格式，如2025-02-03T10:00:00Z
        :type diagnosis_time: str (optional)
        """
        super().__init__()
        self.diagnosis_instance_id = diagnosis_instance_id
        self.diagnosis_instance_status = diagnosis_instance_status
        self.diagnosis_instance_result = diagnosis_instance_result
        self.diagnosis_time = diagnosis_time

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
        if self.diagnosis_instance_id is not None:
            result['diagnosisInstanceId'] = self.diagnosis_instance_id
        if self.diagnosis_instance_status is not None:
            result['diagnosisInstanceStatus'] = self.diagnosis_instance_status
        if self.diagnosis_instance_result is not None:
            result['diagnosisInstanceResult'] = self.diagnosis_instance_result
        if self.diagnosis_time is not None:
            result['diagnosisTime'] = self.diagnosis_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: HistoryDiagnosis

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('diagnosisInstanceId') is not None:
            self.diagnosis_instance_id = m.get('diagnosisInstanceId')
        if m.get('diagnosisInstanceStatus') is not None:
            self.diagnosis_instance_status = m.get('diagnosisInstanceStatus')
        if m.get('diagnosisInstanceResult') is not None:
            self.diagnosis_instance_result = m.get('diagnosisInstanceResult')
        if m.get('diagnosisTime') is not None:
            self.diagnosis_time = m.get('diagnosisTime')
        return self
