"""
Response model for DescribePipelineResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.log_store_view import LogStoreView
from baiducloud_python_sdk_apm.models.mapping import Mapping


class DescribePipelineResponse(BceResponse):
    """
    DescribePipelineResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        id=None,
        name=None,
        state=None,
        mode=None,
        begin_timestamp=None,
        end_timestamp=None,
        service_names=None,
        query=None,
        source_log_store=None,
        column_mapping=None,
        dataset_id=None,
        dataset_name=None,
        created_timestamp=None,
        updated_timestamp=None,
        granule=None,
    ):
        """
        Initialize DescribePipelineResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param id: 数据处理管道 ID。
        :type id: str (optional)

        :param name: 名称。
        :type name: str (optional)

        :param state: 执行状态为RUNNING / PAUSED / SUCCESS / FAILED / TERMINATED。
        :type state: str (optional)

        :param mode: 执行模式为CONTINUOUS / BACKFILL。
        :type mode: str (optional)

        :param begin_timestamp: mode=BACKFILL 时返回。
        :type begin_timestamp: str (optional)

        :param end_timestamp: 结束时间，使用 UTC 时间。
        :type end_timestamp: str (optional)

        :param service_names: 应用名称列表。
        :type service_names: List[str] (optional)

        :param query: 数据检索表达式。
        :type query: str (optional)

        :param source_log_store: source_log_store field
        :type source_log_store: LogStoreView (optional)

        :param column_mapping: column_mapping field
        :type column_mapping: Mapping (optional)

        :param dataset_id: 数据集 ID。
        :type dataset_id: str (optional)

        :param dataset_name: 数据集名称。
        :type dataset_name: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param granule: 数据粒度。SPAN 表示按调用，TRACE 表示按链路。
        :type granule: str (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.id = id
        self.name = name
        self.state = state
        self.mode = mode
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp
        self.service_names = service_names
        self.query = query
        self.source_log_store = source_log_store
        self.column_mapping = column_mapping
        self.dataset_id = dataset_id
        self.dataset_name = dataset_name
        self.created_timestamp = created_timestamp
        self.updated_timestamp = updated_timestamp
        self.granule = granule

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
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.state is not None:
            result['state'] = self.state
        if self.mode is not None:
            result['mode'] = self.mode
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.service_names is not None:
            result['serviceNames'] = self.service_names
        if self.query is not None:
            result['query'] = self.query
        if self.source_log_store is not None:
            result['sourceLogStore'] = self.source_log_store.to_dict()
        if self.column_mapping is not None:
            result['columnMapping'] = self.column_mapping.to_dict()
        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id
        if self.dataset_name is not None:
            result['datasetName'] = self.dataset_name
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.granule is not None:
            result['granule'] = self.granule
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribePipelineResponse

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
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('serviceNames') is not None:
            self.service_names = m.get('serviceNames')
        if m.get('query') is not None:
            self.query = m.get('query')
        if m.get('sourceLogStore') is not None:
            self.source_log_store = LogStoreView().from_dict(m.get('sourceLogStore'))
        if m.get('columnMapping') is not None:
            self.column_mapping = Mapping().from_dict(m.get('columnMapping'))
        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')
        if m.get('datasetName') is not None:
            self.dataset_name = m.get('datasetName')
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        if m.get('granule') is not None:
            self.granule = m.get('granule')
        return self
