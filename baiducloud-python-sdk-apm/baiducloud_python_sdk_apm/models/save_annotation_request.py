"""
Request entity for SaveAnnotationRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.annotation_answer import AnnotationAnswer


class SaveAnnotationRequest(AbstractModel):
    """
    Request entity for SaveAnnotationRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, trace_id, start_time, end_time, scores, queue_id=None):
        """
        Initialize SaveAnnotationRequest request entity.

        :param trace_id: 待标注的 Trace ID。
        :type trace_id: str (required)

        :param start_time: 源 Trace 开始时间，UTC，精确到毫秒。从队列提交时取队列项的 startTime。
        :type start_time: str (required)

        :param end_time: 源 Trace 结束时间，不能早于开始时间。清空答案时也要传入两个时间。
        :type end_time: str (required)

        :param queue_id: 从队列提交时传当前队列 ID，同时记录本队列项的完成人和提交时间。Trace 详情页提交时省略。
        :type queue_id: str (optional)

        :param scores: 完整的评分项列表，同一 scoreConfigId 只能出现一次。保存时全量覆盖，未传的评分项会被清除。
        :type scores: List[AnnotationAnswer] (required)
        """
        super().__init__()
        self.trace_id = trace_id
        self.start_time = start_time
        self.end_time = end_time
        self.queue_id = queue_id
        self.scores = scores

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
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.queue_id is not None:
            result['queueId'] = self.queue_id
        if self.scores is not None:
            result['scores'] = [i.to_dict() for i in self.scores]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SaveAnnotationRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('queueId') is not None:
            self.queue_id = m.get('queueId')
        if m.get('scores') is not None:
            self.scores = [AnnotationAnswer().from_dict(i) for i in m.get('scores')]
        return self
