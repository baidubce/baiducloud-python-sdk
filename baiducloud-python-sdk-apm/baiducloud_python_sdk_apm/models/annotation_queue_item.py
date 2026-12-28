"""
AnnotationQueueItem information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.annotation_answer import AnnotationAnswer


class AnnotationQueueItem(AbstractModel):
    """
    AnnotationQueueItem
    """

    def __init__(
        self,
        item_id=None,
        object_type=None,
        object_id=None,
        input=None,
        output=None,
        status=None,
        scores=None,
        normalized_score_avg=None,
        annotator=None,
        annotator_name=None,
        annotation_time=None,
        updated_timestamp=None,
        start_time=None,
        end_time=None,
    ):
        """
        Initialize AnnotationQueueItem instance.

        :param item_id: 首次入队时由服务端生成的队列项 ID。
        :type item_id: str (optional)

        :param object_type: 标注对象类型，取 TRACE。
        :type object_type: str (optional)

        :param object_id: 源对象 ID，TRACE 对应 Trace ID。
        :type object_id: str (optional)

        :param input: input attribute
        :type input: object (optional)

        :param output: output attribute
        :type output: object (optional)

        :param status: 待办状态，PENDING 待处理，COMPLETED 已完成。
        :type status: str (optional)

        :param scores: 本队列已填写的评分项，按 scoreConfigId 对应表头。待标注时为 []，编辑前需另查 Trace 完整答案。
        :type scores: List[AnnotationAnswer] (optional)

        :param normalized_score_avg: normalized_score_avg attribute
        :type normalized_score_avg: float (optional)

        :param annotator: 标注人的 IAM 用户 ID，可用于筛选队列项。
        :type annotator: str (optional)

        :param annotator_name: 标注人用户名，未获取到时省略。
        :type annotator_name: str (optional)

        :param annotation_time: 该项最后修改时间，UTC。
        :type annotation_time: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param start_time: 源 Trace 的开始时间，UTC。
        :type start_time: str (optional)

        :param end_time: 源 Trace 的结束时间，UTC。
        :type end_time: str (optional)
        """
        super().__init__()
        self.item_id = item_id
        self.object_type = object_type
        self.object_id = object_id
        self.input = input
        self.output = output
        self.status = status
        self.scores = scores
        self.normalized_score_avg = normalized_score_avg
        self.annotator = annotator
        self.annotator_name = annotator_name
        self.annotation_time = annotation_time
        self.updated_timestamp = updated_timestamp
        self.start_time = start_time
        self.end_time = end_time

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.item_id is not None:
            result['itemId'] = self.item_id
        if self.object_type is not None:
            result['objectType'] = self.object_type
        if self.object_id is not None:
            result['objectId'] = self.object_id
        if self.input is not None:
            result['input'] = self.input
        if self.output is not None:
            result['output'] = self.output
        if self.status is not None:
            result['status'] = self.status
        if self.scores is not None:
            result['scores'] = [i.to_dict() for i in self.scores]
        if self.normalized_score_avg is not None:
            result['normalizedScoreAvg'] = self.normalized_score_avg
        if self.annotator is not None:
            result['annotator'] = self.annotator
        if self.annotator_name is not None:
            result['annotatorName'] = self.annotator_name
        if self.annotation_time is not None:
            result['annotationTime'] = self.annotation_time
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AnnotationQueueItem

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('itemId') is not None:
            self.item_id = m.get('itemId')
        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')
        if m.get('objectId') is not None:
            self.object_id = m.get('objectId')
        if m.get('input') is not None:
            self.input = m.get('input')
        if m.get('output') is not None:
            self.output = m.get('output')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('scores') is not None:
            self.scores = [AnnotationAnswer().from_dict(i) for i in m.get('scores')]
        if m.get('normalizedScoreAvg') is not None:
            self.normalized_score_avg = m.get('normalizedScoreAvg')
        if m.get('annotator') is not None:
            self.annotator = m.get('annotator')
        if m.get('annotatorName') is not None:
            self.annotator_name = m.get('annotatorName')
        if m.get('annotationTime') is not None:
            self.annotation_time = m.get('annotationTime')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        return self
