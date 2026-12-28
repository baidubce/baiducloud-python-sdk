"""
InspectionTaskInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InspectionTaskInfo(AbstractModel):
    """
    InspectionTaskInfo
    """

    def __init__(
        self,
        task_id=None,
        inspection_type=None,
        inspection_status=None,
        inspect_start_time=None,
        inspect_end_time=None,
    ):
        """
        Initialize InspectionTaskInfo instance.

        :param task_id: 巡检任务 ID
        :type task_id: str (optional)

        :param inspection_type: 巡检类型，可选 [ manual（手动）, automatic（自动） ]
        :type inspection_type: str (optional)

        :param inspection_status: inspection_status attribute
        :type inspection_status: str (optional)

        :param inspect_start_time: 巡检开始时间，如 2024-05-14T11:06:11+08:00
        :type inspect_start_time: datetime (optional)

        :param inspect_end_time: 巡检结束时间
        :type inspect_end_time: datetime (optional)
        """
        super().__init__()
        self.task_id = task_id
        self.inspection_type = inspection_type
        self.inspection_status = inspection_status
        self.inspect_start_time = inspect_start_time
        self.inspect_end_time = inspect_end_time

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
        if self.inspection_type is not None:
            result['inspectionType'] = self.inspection_type
        if self.inspection_status is not None:
            result['inspectionStatus'] = self.inspection_status
        if self.inspect_start_time is not None:
            result['inspectStartTime'] = self.inspect_start_time
        if self.inspect_end_time is not None:
            result['inspectEndTime'] = self.inspect_end_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InspectionTaskInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        if m.get('inspectionType') is not None:
            self.inspection_type = m.get('inspectionType')
        if m.get('inspectionStatus') is not None:
            self.inspection_status = m.get('inspectionStatus')
        if m.get('inspectStartTime') is not None:
            self.inspect_start_time = m.get('inspectStartTime')
        if m.get('inspectEndTime') is not None:
            self.inspect_end_time = m.get('inspectEndTime')
        return self
