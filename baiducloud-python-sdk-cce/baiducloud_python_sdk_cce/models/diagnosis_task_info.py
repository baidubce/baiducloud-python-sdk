"""
DiagnosisTaskInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cce.models.target import Target

from baiducloud_python_sdk_cce.models.task_phase import TaskPhase


class DiagnosisTaskInfo(AbstractModel):
    """
    DiagnosisTaskInfo
    """

    def __init__(
        self,
        task_id=None,
        diagnosis_type=None,
        result=None,
        start_time=None,
        end_time=None,
        target=None,
        task_phases=None,
    ):
        """
        Initialize DiagnosisTaskInfo instance.

        :param task_id: 诊断任务 ID
        :type task_id: str (optional)

        :param diagnosis_type: 诊断类型，可选 [ pod, node ]
        :type diagnosis_type: str (optional)

        :param result: 任务结果，可选 [ succeeded（成功）, doing（诊断中）, failed（失败） ]
        :type result: str (optional)

        :param start_time: 任务开始时间
        :type start_time: datetime (optional)

        :param end_time: 任务结束时间
        :type end_time: datetime (optional)

        :param target: target attribute
        :type target: Target (optional)

        :param task_phases: 任务阶段状态列表
        :type task_phases: List[TaskPhase] (optional)
        """
        super().__init__()
        self.task_id = task_id
        self.diagnosis_type = diagnosis_type
        self.result = result
        self.start_time = start_time
        self.end_time = end_time
        self.target = target
        self.task_phases = task_phases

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
        if self.task_id is not None:
            result['taskId'] = self.task_id
        if self.diagnosis_type is not None:
            result['diagnosisType'] = self.diagnosis_type
        if self.result is not None:
            result['result'] = self.result
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.target is not None:
            result['target'] = self.target.to_dict()
        if self.task_phases is not None:
            result['taskPhases'] = [i.to_dict() for i in self.task_phases]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DiagnosisTaskInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        if m.get('diagnosisType') is not None:
            self.diagnosis_type = m.get('diagnosisType')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('target') is not None:
            self.target = Target().from_dict(m.get('target'))
        if m.get('taskPhases') is not None:
            self.task_phases = [TaskPhase().from_dict(i) for i in m.get('taskPhases')]
        return self
