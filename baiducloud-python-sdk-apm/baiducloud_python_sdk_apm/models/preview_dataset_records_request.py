"""
Request entity for PreviewDatasetRecordsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.mapping import Mapping


class PreviewDatasetRecordsRequest(AbstractModel):
    """
    Request entity for PreviewDatasetRecordsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        granule,
        column_mapping,
        service_names=None,
        query=None,
        begin_timestamp=None,
        end_timestamp=None,
        limit=None,
        trace_id=None,
        trace_start_timestamp=None,
    ):
        """
        Initialize PreviewDatasetRecordsRequest request entity.

        :param service_names: 按应用名称过滤，留空表示全部。
        :type service_names: List[str] (optional)

        :param query: 按 BLS 检索语法过滤。
        :type query: str (optional)

        :param granule: 过滤粒度，必填 SPAN 粒度为trace中任意span命中则命中 TRACE 粒度为trace需要命中。
        :type granule: str (required)

        :param begin_timestamp: 开始时间，默认最近一小时。UTC 时间。
        :type begin_timestamp: str (optional)

        :param end_timestamp: 结束时间，默认最近一小时。UTC 时间。
        :type end_timestamp: str (optional)

        :param column_mapping: column_mapping parameter
        :type column_mapping: Mapping (required)

        :param limit: 预览返回条数，默认3条，最大100。
        :type limit: int (optional)

        :param trace_id: 限定预览的 Trace ID。
        :type trace_id: str (optional)

        :param trace_start_timestamp: 源 Trace 的 UTC 开始时间。指定时必须同时提供 traceId，按该时间确定预览窗口。
        :type trace_start_timestamp: str (optional)
        """
        super().__init__()
        self.service_names = service_names
        self.query = query
        self.granule = granule
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp
        self.column_mapping = column_mapping
        self.limit = limit
        self.trace_id = trace_id
        self.trace_start_timestamp = trace_start_timestamp

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.service_names is not None:
            result['serviceNames'] = self.service_names
        if self.query is not None:
            result['query'] = self.query
        if self.granule is not None:
            result['granule'] = self.granule
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.column_mapping is not None:
            result['columnMapping'] = self.column_mapping.to_dict()
        if self.limit is not None:
            result['limit'] = self.limit
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        if self.trace_start_timestamp is not None:
            result['traceStartTimestamp'] = self.trace_start_timestamp
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PreviewDatasetRecordsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceNames') is not None:
            self.service_names = m.get('serviceNames')
        if m.get('query') is not None:
            self.query = m.get('query')
        if m.get('granule') is not None:
            self.granule = m.get('granule')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('columnMapping') is not None:
            self.column_mapping = Mapping().from_dict(m.get('columnMapping'))
        if m.get('limit') is not None:
            self.limit = m.get('limit')
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        if m.get('traceStartTimestamp') is not None:
            self.trace_start_timestamp = m.get('traceStartTimestamp')
        return self
