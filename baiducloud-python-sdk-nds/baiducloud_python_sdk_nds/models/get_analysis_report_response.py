"""
Request entity for GetAnalysisReportResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_nds.models.node import Node


class GetAnalysisReportResponse(BceResponse):
    """
    GetAnalysisReportResponse
    """

    def __init__(
        self,
        report_id=None,
        path_id=None,
        status=None,
        reachability=None,
        report_details=None,
        path_details=None,
        create_time=None,
    ):
        """
        Initialize GetAnalysisReportResponse response.

        :param report_id: 分析报告ID
        :type report_id: str (optional)

        :param path_id: 关联的路径ID
        :type path_id: str (optional)

        :param status: 分析状态，取值：Init（初始化）、Running（分析中）、Finish（已完成）
        :type status: str (optional)

        :param reachability: 分析结果，取值：Reachable（可达）、Unreachable（不可达）、Unknown（未知）
        :type reachability: str (optional)

        :param report_details: 路径分析报告的详细信息，包含路径分析的详细结果和诊断信息。
        :type report_details: List[Node] (optional)

        :param path_details: 网络路径的详细信息，包含源和目标的相关信息，如 ID、类型、IP 地址、端口和协议等
        :type path_details: str (optional)

        :param create_time: 创建时间，UTC格式
        :type create_time: str (optional)
        """
        super().__init__()
        self.report_id = report_id
        self.path_id = path_id
        self.status = status
        self.reachability = reachability
        self.report_details = report_details
        self.path_details = path_details
        self.create_time = create_time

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
        if self.report_id is not None:
            result['reportId'] = self.report_id
        if self.path_id is not None:
            result['pathId'] = self.path_id
        if self.status is not None:
            result['status'] = self.status
        if self.reachability is not None:
            result['reachability'] = self.reachability
        if self.report_details is not None:
            result['reportDetails'] = [i.to_dict() for i in self.report_details]
        if self.path_details is not None:
            result['pathDetails'] = self.path_details
        if self.create_time is not None:
            result['createTime'] = self.create_time
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetAnalysisReportResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('reportId') is not None:
            self.report_id = m.get('reportId')
        if m.get('pathId') is not None:
            self.path_id = m.get('pathId')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('reachability') is not None:
            self.reachability = m.get('reachability')
        if m.get('reportDetails') is not None:
            self.report_details = [Node().from_dict(i) for i in m.get('reportDetails')]
        if m.get('pathDetails') is not None:
            self.path_details = m.get('pathDetails')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        return self
