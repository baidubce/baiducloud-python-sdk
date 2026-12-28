"""
Response model for GetReportConfigResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cce.models.reporter_type_config import ReporterTypeConfig


class GetReportConfigResponse(BceResponse):
    """
    GetReportConfigResponse
    """

    def __init__(self, reporter_type_list=None):
        """
        Initialize GetReportConfigResponse response.

        :param reporter_type_list: 报告发送类型配置列表
        :type reporter_type_list: List[ReporterTypeConfig] (optional)
        """
        super().__init__()
        self.reporter_type_list = reporter_type_list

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
        if self.reporter_type_list is not None:
            result['reporterTypeList'] = [i.to_dict() for i in self.reporter_type_list]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetReportConfigResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('reporterTypeList') is not None:
            self.reporter_type_list = [ReporterTypeConfig().from_dict(i) for i in m.get('reporterTypeList')]
        return self
