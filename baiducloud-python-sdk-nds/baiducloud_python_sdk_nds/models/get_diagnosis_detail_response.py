"""
Request entity for GetDiagnosisDetailResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_nds.models.diagnosis_category_item import DiagnosisCategoryItem


class GetDiagnosisDetailResponse(BceResponse):
    """
    GetDiagnosisDetailResponse
    """

    def __init__(
        self,
        resource_instance_id=None,
        diagnosis_instance_id=None,
        diagnosis_time=None,
        diagnosis_instance_result=None,
        diagnosis_category_items=None,
    ):
        """
        Initialize GetDiagnosisDetailResponse response.

        :param resource_instance_id: 实例ID
        :type resource_instance_id: str (optional)

        :param diagnosis_instance_id: 诊断记录ID
        :type diagnosis_instance_id: str (optional)

        :param diagnosis_time: 诊断时间，UTC格式，如2025-02-03T10:00:00Z
        :type diagnosis_time: str (optional)

        :param diagnosis_instance_result: 诊断结果，取值范围：normal（正常）、warning（告警）、critical（严重）
        :type diagnosis_instance_result: str (optional)

        :param diagnosis_category_items: 诊断项分类列表
        :type diagnosis_category_items: List[DiagnosisCategoryItem] (optional)
        """
        super().__init__()
        self.resource_instance_id = resource_instance_id
        self.diagnosis_instance_id = diagnosis_instance_id
        self.diagnosis_time = diagnosis_time
        self.diagnosis_instance_result = diagnosis_instance_result
        self.diagnosis_category_items = diagnosis_category_items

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
        if self.resource_instance_id is not None:
            result['resourceInstanceId'] = self.resource_instance_id
        if self.diagnosis_instance_id is not None:
            result['diagnosisInstanceId'] = self.diagnosis_instance_id
        if self.diagnosis_time is not None:
            result['diagnosisTime'] = self.diagnosis_time
        if self.diagnosis_instance_result is not None:
            result['diagnosisInstanceResult'] = self.diagnosis_instance_result
        if self.diagnosis_category_items is not None:
            result['diagnosisCategoryItems'] = [i.to_dict() for i in self.diagnosis_category_items]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetDiagnosisDetailResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('resourceInstanceId') is not None:
            self.resource_instance_id = m.get('resourceInstanceId')
        if m.get('diagnosisInstanceId') is not None:
            self.diagnosis_instance_id = m.get('diagnosisInstanceId')
        if m.get('diagnosisTime') is not None:
            self.diagnosis_time = m.get('diagnosisTime')
        if m.get('diagnosisInstanceResult') is not None:
            self.diagnosis_instance_result = m.get('diagnosisInstanceResult')
        if m.get('diagnosisCategoryItems') is not None:
            self.diagnosis_category_items = [
                DiagnosisCategoryItem().from_dict(i) for i in m.get('diagnosisCategoryItems')
            ]
        return self
