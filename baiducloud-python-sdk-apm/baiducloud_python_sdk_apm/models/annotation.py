"""
Annotation information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.annotation_answer import AnnotationAnswer


class Annotation(AbstractModel):
    """
    Annotation
    """

    def __init__(
        self, start_time=None, end_time=None, scores=None, annotator=None, annotator_name=None, annotation_time=None
    ):
        """
        Initialize Annotation instance.

        :param start_time: 最近一次保存时提交的源 Trace 起止时间，UTC，精确到毫秒。
        :type start_time: str (optional)

        :param end_time: 结束时间，使用 UTC 时间。
        :type end_time: str (optional)

        :param scores: 按最后修改时间倒序排列的评分项，同一评分项只保留一个当前答案。
        :type scores: List[AnnotationAnswer] (optional)

        :param annotator: 标注人的 IAM 用户 ID，可用于筛选队列项。
        :type annotator: str (optional)

        :param annotator_name: 标注人用户名，未获取到时省略。
        :type annotator_name: str (optional)

        :param annotation_time: UTC，精确到毫秒。无 queueId 时来源为 Trace 详情页。
        :type annotation_time: str (optional)
        """
        super().__init__()
        self.start_time = start_time
        self.end_time = end_time
        self.scores = scores
        self.annotator = annotator
        self.annotator_name = annotator_name
        self.annotation_time = annotation_time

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
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.scores is not None:
            result['scores'] = [i.to_dict() for i in self.scores]
        if self.annotator is not None:
            result['annotator'] = self.annotator
        if self.annotator_name is not None:
            result['annotatorName'] = self.annotator_name
        if self.annotation_time is not None:
            result['annotationTime'] = self.annotation_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Annotation

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('scores') is not None:
            self.scores = [AnnotationAnswer().from_dict(i) for i in m.get('scores')]
        if m.get('annotator') is not None:
            self.annotator = m.get('annotator')
        if m.get('annotatorName') is not None:
            self.annotator_name = m.get('annotatorName')
        if m.get('annotationTime') is not None:
            self.annotation_time = m.get('annotationTime')
        return self
