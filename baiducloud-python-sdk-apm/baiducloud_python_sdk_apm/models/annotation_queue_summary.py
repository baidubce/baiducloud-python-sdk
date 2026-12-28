"""
AnnotationQueueSummary information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AnnotationQueueSummary(AbstractModel):
    """
    AnnotationQueueSummary
    """

    def __init__(
        self,
        queue_id=None,
        name=None,
        description=None,
        score_config_ids=None,
        required_score_config_ids=None,
        reason_enabled_score_config_ids=None,
        reason_required_score_config_ids=None,
        completed_count=None,
        pending_count=None,
        updated_timestamp=None,
    ):
        """
        Initialize AnnotationQueueSummary instance.

        :param queue_id: 标注队列 ID。
        :type queue_id: str (optional)

        :param name: 队列名称。
        :type name: str (optional)

        :param description: 向审核人展示的队列说明，未填写时为 null。
        :type description: str (optional)

        :param score_config_ids: 本队列的评分项配置 ID，数组顺序即表单顺序。
        :type score_config_ids: List[str] (optional)

        :param required_score_config_ids: 完成审核时必须填写的评分项 ID。
        :type required_score_config_ids: List[str] (optional)

        :param reason_enabled_score_config_ids: 展示判定理由输入框的评分项，须为 scoreConfigIds 的子集。
        :type reason_enabled_score_config_ids: List[str] (optional)

        :param reason_required_score_config_ids: 要求填写判定理由的评分项 ID，必须是 reasonEnabledScoreConfigIds 的子集。
        :type reason_required_score_config_ids: List[str] (optional)

        :param completed_count: 本队列已标注的 Trace 数，按队列项状态 COMPLETED 统计。
        :type completed_count: int (optional)

        :param pending_count: 本队列待标注的 Trace 数，按队列项状态 PENDING 统计。
        :type pending_count: int (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)
        """
        super().__init__()
        self.queue_id = queue_id
        self.name = name
        self.description = description
        self.score_config_ids = score_config_ids
        self.required_score_config_ids = required_score_config_ids
        self.reason_enabled_score_config_ids = reason_enabled_score_config_ids
        self.reason_required_score_config_ids = reason_required_score_config_ids
        self.completed_count = completed_count
        self.pending_count = pending_count
        self.updated_timestamp = updated_timestamp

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
        if self.completed_count is not None:
            result['completedCount'] = self.completed_count
        if self.pending_count is not None:
            result['pendingCount'] = self.pending_count
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AnnotationQueueSummary

        :raises TypeError: If input is not a dictionary type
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
        if m.get('completedCount') is not None:
            self.completed_count = m.get('completedCount')
        if m.get('pendingCount') is not None:
            self.pending_count = m.get('pendingCount')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        return self
