"""
Request entity for ExportAnnotationQueueItemsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExportAnnotationQueueItemsRequest(AbstractModel):
    """
    Request entity for ExportAnnotationQueueItemsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, queue_id, export_format, trace_ids=None):
        """
        Initialize ExportAnnotationQueueItemsRequest request entity.

        :param queue_id: 标注队列 ID。
        :type queue_id: str (required)

        :param trace_ids: 只导出勾选的 Trace。省略时导出整个队列，传 []、null 或空白 ID 返回 400。
        :type trace_ids: List[str] (optional)

        :param export_format: 下载文件格式。支持 CSV 和 JSONL，区分大小写。
        :type export_format: str (required)
        """
        super().__init__()
        self.queue_id = queue_id
        self.trace_ids = trace_ids
        self.export_format = export_format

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
        if self.queue_id is not None:
            result['queueId'] = self.queue_id
        if self.trace_ids is not None:
            result['traceIds'] = self.trace_ids
        if self.export_format is not None:
            result['exportFormat'] = self.export_format
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExportAnnotationQueueItemsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('queueId') is not None:
            self.queue_id = m.get('queueId')
        if m.get('traceIds') is not None:
            self.trace_ids = m.get('traceIds')
        if m.get('exportFormat') is not None:
            self.export_format = m.get('exportFormat')
        return self
