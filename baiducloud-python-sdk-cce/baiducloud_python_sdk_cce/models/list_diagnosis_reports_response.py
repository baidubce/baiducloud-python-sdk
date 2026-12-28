"""
Response model for ListDiagnosisReportsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cce.models.diagnosis_task_info import DiagnosisTaskInfo


class ListDiagnosisReportsResponse(BceResponse):
    """
    ListDiagnosisReportsResponse
    """

    def __init__(
        self,
        order_by=None,
        order=None,
        page_no=None,
        page_size=None,
        total_count=None,
        result_filter=None,
        diagnosis_reports=None,
    ):
        """
        Initialize ListDiagnosisReportsResponse response.

        :param order_by: 排序字段，默认为任务开始时间
        :type order_by: str (optional)

        :param order: 排序方式，desc 倒序（默认），asc 升序
        :type order: str (optional)

        :param page_no: 当前页码
        :type page_no: int (optional)

        :param page_size: 当前页诊断任务个数
        :type page_size: int (optional)

        :param total_count: 诊断任务总个数
        :type total_count: int (optional)

        :param result_filter: 结果过滤条件
        :type result_filter: str (optional)

        :param diagnosis_reports: 诊断任务列表
        :type diagnosis_reports: List[DiagnosisTaskInfo] (optional)
        """
        super().__init__()
        self.order_by = order_by
        self.order = order
        self.page_no = page_no
        self.page_size = page_size
        self.total_count = total_count
        self.result_filter = result_filter
        self.diagnosis_reports = diagnosis_reports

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
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.order is not None:
            result['order'] = self.order
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.result_filter is not None:
            result['resultFilter'] = self.result_filter
        if self.diagnosis_reports is not None:
            result['diagnosisReports'] = [i.to_dict() for i in self.diagnosis_reports]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListDiagnosisReportsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('resultFilter') is not None:
            self.result_filter = m.get('resultFilter')
        if m.get('diagnosisReports') is not None:
            self.diagnosis_reports = [DiagnosisTaskInfo().from_dict(i) for i in m.get('diagnosisReports')]
        return self
