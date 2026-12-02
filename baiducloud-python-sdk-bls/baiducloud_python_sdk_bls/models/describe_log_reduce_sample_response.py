"""
Request entity for DescribeLogReduceSampleResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_bls.models.result_set import ResultSet
from baiducloud_python_sdk_bls.models.dataset_scan_info import DatasetScanInfo


class DescribeLogReduceSampleResponse(BceResponse):
    """
    DescribeLogReduceSampleResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        is_phrase_query=None,
        result_set=None,
        dataset_scan_info=None,
        next_marker=None,
    ):
        """
        Initialize DescribeLogReduceSampleResponse response.

        :param success: 请求是否成功
        :type success: bool (optional)

        :param code: 请求码，成功为 OK，错误为具体的错误码
        :type code: str (optional)

        :param message: 请求成功为空，失败为具体的错误信息
        :type message: str (optional)

        :param is_phrase_query: 是否为短语查询
        :type is_phrase_query: bool (optional)

        :param result_set: result_set field
        :type result_set: ResultSet (optional)

        :param dataset_scan_info: dataset_scan_info field
        :type dataset_scan_info: DatasetScanInfo (optional)

        :param next_marker: 当还有更多样例日志时返回，标记下一页位置
        :type next_marker: str (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.is_phrase_query = is_phrase_query
        self.result_set = result_set
        self.dataset_scan_info = dataset_scan_info
        self.next_marker = next_marker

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
        if self.success is not None:
            result['success'] = self.success
        if self.code is not None:
            result['code'] = self.code
        if self.message is not None:
            result['message'] = self.message
        if self.is_phrase_query is not None:
            result['isPhraseQuery'] = self.is_phrase_query
        if self.result_set is not None:
            result['resultSet'] = self.result_set.to_dict()
        if self.dataset_scan_info is not None:
            result['datasetScanInfo'] = self.dataset_scan_info.to_dict()
        if self.next_marker is not None:
            result['nextMarker'] = self.next_marker
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeLogReduceSampleResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('isPhraseQuery') is not None:
            self.is_phrase_query = m.get('isPhraseQuery')
        if m.get('resultSet') is not None:
            self.result_set = ResultSet().from_dict(m.get('resultSet'))
        if m.get('datasetScanInfo') is not None:
            self.dataset_scan_info = DatasetScanInfo().from_dict(m.get('datasetScanInfo'))
        if m.get('nextMarker') is not None:
            self.next_marker = m.get('nextMarker')
        return self
