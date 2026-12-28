"""
Request entity for UpdateAnnotationQueueRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateAnnotationQueueRequest(AbstractModel):
    """
    Request entity for UpdateAnnotationQueueRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        queue_id,
        name=None,
        description=None,
        score_config_ids=None,
        required_score_config_ids=None,
        reason_enabled_score_config_ids=None,
        reason_required_score_config_ids=None,
    ):
        """
        Initialize UpdateAnnotationQueueRequest request entity.

        :param queue_id: 标注队列 ID。以下字段至少传一项，省略时保留原值。
        :type queue_id: str (required)

        :param name: 新的队列名称，1–20 个字符，仅支持汉字、英文字母、数字、短横线和下划线。同租户同实例内队列名称唯一，区分大小写。
        :type name: str (optional)

        :param description: 新的队列说明，最多 200 个字符，null 或空串清除。
        :type description: str (optional)

        :param score_config_ids: 替换表单评分项及顺序。至少保留一个有效评分项，不能重复或传 []。
        :type score_config_ids: List[str] (optional)

        :param required_score_config_ids: 替换必填评分项，须为 scoreConfigIds 的子集。以下三个数组均可传 [] 清空。
        :type required_score_config_ids: List[str] (optional)

        :param reason_enabled_score_config_ids: 展示判定理由输入框的评分项，须为 scoreConfigIds 的子集。
        :type reason_enabled_score_config_ids: List[str] (optional)

        :param reason_required_score_config_ids: 要求填写判定理由的评分项 ID，必须是 reasonEnabledScoreConfigIds 的子集。
        :type reason_required_score_config_ids: List[str] (optional)
        """
        super().__init__()
        self.queue_id = queue_id
        self.name = name
        self.description = description
        self.score_config_ids = score_config_ids
        self.required_score_config_ids = required_score_config_ids
        self.reason_enabled_score_config_ids = reason_enabled_score_config_ids
        self.reason_required_score_config_ids = reason_required_score_config_ids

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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.score_config_ids is not None:
            result['scoreConfigIds'] = self.score_config_ids
        if self.required_score_config_ids is not None:
            result['requiredScoreConfigIds'] = self.required_score_config_ids
        if self.reason_enabled_score_config_ids is not None:
            result['reasonEnabledScoreConfigIds'] = self.reason_enabled_score_config_ids
        if self.reason_required_score_config_ids is not None:
            result['reasonRequiredScoreConfigIds'] = self.reason_required_score_config_ids
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateAnnotationQueueRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('queueId') is not None:
            self.queue_id = m.get('queueId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('scoreConfigIds') is not None:
            self.score_config_ids = m.get('scoreConfigIds')
        if m.get('requiredScoreConfigIds') is not None:
            self.required_score_config_ids = m.get('requiredScoreConfigIds')
        if m.get('reasonEnabledScoreConfigIds') is not None:
            self.reason_enabled_score_config_ids = m.get('reasonEnabledScoreConfigIds')
        if m.get('reasonRequiredScoreConfigIds') is not None:
            self.reason_required_score_config_ids = m.get('reasonRequiredScoreConfigIds')
        return self
