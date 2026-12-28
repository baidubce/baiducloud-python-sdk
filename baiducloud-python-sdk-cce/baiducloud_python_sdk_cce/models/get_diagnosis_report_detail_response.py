"""
Response model for GetDiagnosisReportDetailResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cce.models.target import Target
from baiducloud_python_sdk_cce.models.conclusion import Conclusion


class GetDiagnosisReportDetailResponse(BceResponse):
    """
    GetDiagnosisReportDetailResponse
    """

    def __init__(
        self,
        task_id=None,
        diagnosis_type=None,
        completed=None,
        task_result=None,
        start_time=None,
        end_time=None,
        items_count=None,
        target=None,
        report_items=None,
        conclusion=None,
    ):
        """
        Initialize GetDiagnosisReportDetailResponse response.

        :param task_id: 诊断任务 ID
        :type task_id: str (optional)

        :param diagnosis_type: 诊断类型，可选 [ pod, node ]
        :type diagnosis_type: str (optional)

        :param completed: 诊断报告是否完成
        :type completed: bool (optional)

        :param task_result: task_result field
        :type task_result: str (optional)

        :param start_time: 任务开始时间
        :type start_time: datetime (optional)

        :param end_time: 任务结束时间
        :type end_time: datetime (optional)

        :param items_count: 任务执行的诊断项数量
        :type items_count: int (optional)

        :param target: target field
        :type target: Target (optional)

        :param report_items: 诊断项列表，外层 key 为诊断项类别，内层 key 为诊断项英文名
        :type report_items: Dict[str, Dict[str, DiagnosisReportItem]] (optional)

        :param conclusion: conclusion field
        :type conclusion: Conclusion (optional)
        """
        super().__init__()
        self.task_id = task_id
        self.diagnosis_type = diagnosis_type
        self.completed = completed
        self.task_result = task_result
        self.start_time = start_time
        self.end_time = end_time
        self.items_count = items_count
        self.target = target
        self.report_items = report_items
        self.conclusion = conclusion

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
        if self.task_id is not None:
            result['taskId'] = self.task_id
        if self.diagnosis_type is not None:
            result['diagnosisType'] = self.diagnosis_type
        if self.completed is not None:
            result['completed'] = self.completed
        if self.task_result is not None:
            result['taskResult'] = self.task_result
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.items_count is not None:
            result['itemsCount'] = self.items_count
        if self.target is not None:
            result['target'] = self.target.to_dict()
        if self.report_items is not None:
            result['reportItems'] = self.report_items
        if self.conclusion is not None:
            result['conclusion'] = self.conclusion.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetDiagnosisReportDetailResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        if m.get('diagnosisType') is not None:
            self.diagnosis_type = m.get('diagnosisType')
        if m.get('completed') is not None:
            self.completed = m.get('completed')
        if m.get('taskResult') is not None:
            self.task_result = m.get('taskResult')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('itemsCount') is not None:
            self.items_count = m.get('itemsCount')
        if m.get('target') is not None:
            self.target = Target().from_dict(m.get('target'))
        if m.get('reportItems') is not None:
            self.report_items = m.get('reportItems')
        if m.get('conclusion') is not None:
            self.conclusion = Conclusion().from_dict(m.get('conclusion'))
        return self
