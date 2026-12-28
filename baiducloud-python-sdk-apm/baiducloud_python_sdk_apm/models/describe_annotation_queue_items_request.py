"""
Request entity for DescribeAnnotationQueueItemsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.annotation_score_filter import AnnotationScoreFilter


class DescribeAnnotationQueueItemsRequest(AbstractModel):
    """
    Request entity for DescribeAnnotationQueueItemsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        queue_id,
        page_no,
        page_size,
        status=None,
        trace_ids=None,
        annotator=None,
        input_output_keyword=None,
        min_normalized_score_avg=None,
        max_normalized_score_avg=None,
        score_filters=None,
        order_by=None,
        order=None,
    ):
        """
        Initialize DescribeAnnotationQueueItemsRequest request entity.

        :param queue_id: 标注队列 ID。
        :type queue_id: str (required)

        :param status: 筛选 PENDING 或 COMPLETED，省略查全部。
        :type status: str (optional)

        :param trace_ids: 按 Trace ID 精确匹配。
        :type trace_ids: List[str] (optional)

        :param annotator: 标注人的 IAM 用户 ID，可用于筛选队列项。
        :type annotator: str (optional)

        :param input_output_keyword: 按 BLS 分词匹配，Trace 的输入或输出任一命中即可。去掉首尾空白后为空则忽略。
        :type input_output_keyword: str (optional)

        :param min_normalized_score_avg: 综合评分下限，含此值。上下限取值均为 [0, 1]，可单独传。传任一端时，未计分的 Trace 不命中。
        :type min_normalized_score_avg: float (optional)

        :param max_normalized_score_avg: 综合评分上限，含此值。两端都传时，上限不得小于下限。
        :type max_normalized_score_avg: float (optional)

        :param score_filters: 按本队列评分项及取值筛选，只匹配已完成项。各条件取交集，先筛选再分页。
        :type score_filters: List[AnnotationScoreFilter] (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param order: asc 升序，desc 降序，默认 desc。
        :type order: str (optional)

        :param page_no: 页码，从1开始计数。
        :type page_no: int (required)

        :param page_size: 每页数量，取值[1, 100]。
        :type page_size: int (required)
        """
        super().__init__()
        self.queue_id = queue_id
        self.status = status
        self.trace_ids = trace_ids
        self.annotator = annotator
        self.input_output_keyword = input_output_keyword
        self.min_normalized_score_avg = min_normalized_score_avg
        self.max_normalized_score_avg = max_normalized_score_avg
        self.score_filters = score_filters
        self.order_by = order_by
        self.order = order
        self.page_no = page_no
        self.page_size = page_size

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
        if self.status is not None:
            result['status'] = self.status
        if self.trace_ids is not None:
            result['traceIds'] = self.trace_ids
        if self.annotator is not None:
            result['annotator'] = self.annotator
        if self.input_output_keyword is not None:
            result['inputOutputKeyword'] = self.input_output_keyword
        if self.min_normalized_score_avg is not None:
            result['minNormalizedScoreAvg'] = self.min_normalized_score_avg
        if self.max_normalized_score_avg is not None:
            result['maxNormalizedScoreAvg'] = self.max_normalized_score_avg
        if self.score_filters is not None:
            result['scoreFilters'] = [i.to_dict() for i in self.score_filters]
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.order is not None:
            result['order'] = self.order
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeAnnotationQueueItemsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('queueId') is not None:
            self.queue_id = m.get('queueId')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('traceIds') is not None:
            self.trace_ids = m.get('traceIds')
        if m.get('annotator') is not None:
            self.annotator = m.get('annotator')
        if m.get('inputOutputKeyword') is not None:
            self.input_output_keyword = m.get('inputOutputKeyword')
        if m.get('minNormalizedScoreAvg') is not None:
            self.min_normalized_score_avg = m.get('minNormalizedScoreAvg')
        if m.get('maxNormalizedScoreAvg') is not None:
            self.max_normalized_score_avg = m.get('maxNormalizedScoreAvg')
        if m.get('scoreFilters') is not None:
            self.score_filters = [AnnotationScoreFilter().from_dict(i) for i in m.get('scoreFilters')]
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
