"""
DiagnosisInstance information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DiagnosisInstance(AbstractModel):
    """
    DiagnosisInstance
    """

    def __init__(
        self,
        resource_instance_id=None,
        resource_type=None,
        resource_region=None,
        description=None,
        count=None,
        diagnosis_instance_status=None,
        diagnosis_time=None,
        diagnosis_instance_result=None,
        diagnosis_instance_id=None,
        resource_deleted=None,
    ):
        """
        Initialize DiagnosisInstance instance.

        :param resource_instance_id: 实例ID
        :type resource_instance_id: str (optional)

        :param resource_type: 实例类型
        :type resource_type: str (optional)

        :param resource_region: 实例所属地域
        :type resource_region: str (optional)

        :param description: 诊断任务描述信息
        :type description: str (optional)

        :param count: 累计诊断次数
        :type count: int (optional)

        :param diagnosis_instance_status: diagnosis_instance_status attribute
        :type diagnosis_instance_status: str (optional)

        :param diagnosis_time: 最近一次诊断时间，UTC格式，如2025-02-03T10:00:00Z
        :type diagnosis_time: str (optional)

        :param diagnosis_instance_result: 最近一次诊断结果，取值范围：normal（正常）、warning（告警）、critical（严重）
        :type diagnosis_instance_result: str (optional)

        :param diagnosis_instance_id: 最近一次诊断记录ID
        :type diagnosis_instance_id: str (optional)

        :param resource_deleted: 实例是否已删除
        :type resource_deleted: bool (optional)
        """
        super().__init__()
        self.resource_instance_id = resource_instance_id
        self.resource_type = resource_type
        self.resource_region = resource_region
        self.description = description
        self.count = count
        self.diagnosis_instance_status = diagnosis_instance_status
        self.diagnosis_time = diagnosis_time
        self.diagnosis_instance_result = diagnosis_instance_result
        self.diagnosis_instance_id = diagnosis_instance_id
        self.resource_deleted = resource_deleted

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
        if self.resource_instance_id is not None:
            result['resourceInstanceId'] = self.resource_instance_id
        if self.resource_type is not None:
            result['resourceType'] = self.resource_type
        if self.resource_region is not None:
            result['resourceRegion'] = self.resource_region
        if self.description is not None:
            result['description'] = self.description
        if self.count is not None:
            result['count'] = self.count
        if self.diagnosis_instance_status is not None:
            result['diagnosisInstanceStatus'] = self.diagnosis_instance_status
        if self.diagnosis_time is not None:
            result['diagnosisTime'] = self.diagnosis_time
        if self.diagnosis_instance_result is not None:
            result['diagnosisInstanceResult'] = self.diagnosis_instance_result
        if self.diagnosis_instance_id is not None:
            result['diagnosisInstanceId'] = self.diagnosis_instance_id
        if self.resource_deleted is not None:
            result['resourceDeleted'] = self.resource_deleted
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DiagnosisInstance

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('resourceInstanceId') is not None:
            self.resource_instance_id = m.get('resourceInstanceId')
        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')
        if m.get('resourceRegion') is not None:
            self.resource_region = m.get('resourceRegion')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('count') is not None:
            self.count = m.get('count')
        if m.get('diagnosisInstanceStatus') is not None:
            self.diagnosis_instance_status = m.get('diagnosisInstanceStatus')
        if m.get('diagnosisTime') is not None:
            self.diagnosis_time = m.get('diagnosisTime')
        if m.get('diagnosisInstanceResult') is not None:
            self.diagnosis_instance_result = m.get('diagnosisInstanceResult')
        if m.get('diagnosisInstanceId') is not None:
            self.diagnosis_instance_id = m.get('diagnosisInstanceId')
        if m.get('resourceDeleted') is not None:
            self.resource_deleted = m.get('resourceDeleted')
        return self
