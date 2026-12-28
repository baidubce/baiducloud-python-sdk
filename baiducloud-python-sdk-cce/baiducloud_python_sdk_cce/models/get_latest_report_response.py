"""
GetLatestReportResponse information
"""

from baiducloud_python_sdk_core.bce_response import BceResponse

from baiducloud_python_sdk_cce.models.inspection_item_info import InspectionItemInfo


class GetLatestReportResponse(BceResponse):
    """
    GetLatestReportResponse
    """

    def __init__(
        self,
        task_id=None,
        inspection_items_count=None,
        report_items=None,
        inspect_start_time=None,
        report_delivery_status=None,
    ):
        """
        Initialize GetLatestReportResponse instance.

        :param task_id: 巡检任务 ID
        :type task_id: str (optional)

        :param inspection_items_count: 巡检项数量
        :type inspection_items_count: int (optional)

        :param report_items: 巡检项详细信息列表，外层 key 为巡检项类别，内层 key 为巡检项英文名
        :type report_items: Dict[str, Dict[str, InspectionItemInfo]] (optional)

        :param inspect_start_time: 巡检开始时间
        :type inspect_start_time: datetime (optional)

        :param report_delivery_status: report_delivery_status attribute
        :type report_delivery_status: object (optional)
        """
        super().__init__()
        self.task_id = task_id
        self.inspection_items_count = inspection_items_count
        self.report_items = report_items
        self.inspect_start_time = inspect_start_time
        self.report_delivery_status = report_delivery_status

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        Includes metadata from the parent BceResponse class.

        :return: Dictionary representation of the model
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
        if self.inspection_items_count is not None:
            result['inspectionItemsCount'] = self.inspection_items_count
        if self.report_items is not None:
            result['reportItems'] = self.report_items
        if self.inspect_start_time is not None:
            result['inspectStartTime'] = self.inspect_start_time
        if self.report_delivery_status is not None:
            result['reportDeliveryStatus'] = self.report_delivery_status
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetLatestReportResponse

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        if m.get('inspectionItemsCount') is not None:
            self.inspection_items_count = m.get('inspectionItemsCount')
        if m.get('reportItems') is not None:
            self.report_items = m.get('reportItems')
        if m.get('inspectStartTime') is not None:
            self.inspect_start_time = m.get('inspectStartTime')
        if m.get('reportDeliveryStatus') is not None:
            self.report_delivery_status = m.get('reportDeliveryStatus')
        return self
