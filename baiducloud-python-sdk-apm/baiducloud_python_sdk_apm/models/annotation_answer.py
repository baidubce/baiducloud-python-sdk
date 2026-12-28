"""
AnnotationAnswer information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AnnotationAnswer(AbstractModel):
    """
    AnnotationAnswer
    """

    def __init__(
        self,
        score_config_id=None,
        data_type=None,
        value=None,
        reason=None,
        annotator=None,
        annotator_name=None,
        annotation_time=None,
        queue_id=None,
        queue_name=None,
    ):
        """
        Initialize AnnotationAnswer instance.

        :param score_config_id: 评分项配置 ID。
        :type score_config_id: str (optional)

        :param data_type: 评分类型。enum 为枚举，number 为数值，boolean 为布尔，text 为文本。
        :type data_type: str (optional)

        :param value: value attribute
        :type value: object (optional)

        :param reason: 该项的判定理由，未填写时省略。
        :type reason: str (optional)

        :param annotator: 标注人的 IAM 用户 ID，可用于筛选队列项。
        :type annotator: str (optional)

        :param annotator_name: 标注人用户名，未获取到时省略。
        :type annotator_name: str (optional)

        :param annotation_time: 该项最后修改时间，UTC。
        :type annotation_time: str (optional)

        :param queue_id: 来源队列 ID，供跳转。直接从 Trace 详情修改时省略队列字段。
        :type queue_id: str (optional)

        :param queue_name: 修改时的来源队列名称。
        :type queue_name: str (optional)
        """
        super().__init__()
        self.score_config_id = score_config_id
        self.data_type = data_type
        self.value = value
        self.reason = reason
        self.annotator = annotator
        self.annotator_name = annotator_name
        self.annotation_time = annotation_time
        self.queue_id = queue_id
        self.queue_name = queue_name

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
        if self.score_config_id is not None:
            result['scoreConfigId'] = self.score_config_id
        if self.data_type is not None:
            result['dataType'] = self.data_type
        if self.value is not None:
            result['value'] = self.value
        if self.reason is not None:
            result['reason'] = self.reason
        if self.annotator is not None:
            result['annotator'] = self.annotator
        if self.annotator_name is not None:
            result['annotatorName'] = self.annotator_name
        if self.annotation_time is not None:
            result['annotationTime'] = self.annotation_time
        if self.queue_id is not None:
            result['queueId'] = self.queue_id
        if self.queue_name is not None:
            result['queueName'] = self.queue_name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AnnotationAnswer

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('scoreConfigId') is not None:
            self.score_config_id = m.get('scoreConfigId')
        if m.get('dataType') is not None:
            self.data_type = m.get('dataType')
        if m.get('value') is not None:
            self.value = m.get('value')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        if m.get('annotator') is not None:
            self.annotator = m.get('annotator')
        if m.get('annotatorName') is not None:
            self.annotator_name = m.get('annotatorName')
        if m.get('annotationTime') is not None:
            self.annotation_time = m.get('annotationTime')
        if m.get('queueId') is not None:
            self.queue_id = m.get('queueId')
        if m.get('queueName') is not None:
            self.queue_name = m.get('queueName')
        return self
