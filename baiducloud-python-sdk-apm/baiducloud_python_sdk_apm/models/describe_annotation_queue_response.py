"""
Response model for DescribeAnnotationQueueResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.annotation_score_statistic import AnnotationScoreStatistic


class DescribeAnnotationQueueResponse(BceResponse):
    """
    DescribeAnnotationQueueResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        queue_id=None,
        name=None,
        description=None,
        score_config_ids=None,
        required_score_config_ids=None,
        reason_enabled_score_config_ids=None,
        reason_required_score_config_ids=None,
        pending_count=None,
        completed_count=None,
        normalized_score_avg=None,
        score_config_statistics=None,
    ):
        """
        Initialize DescribeAnnotationQueueResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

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

        :param pending_count: 该队列中待标注的 Trace 数（PENDING）。
        :type pending_count: int (optional)

        :param completed_count: 该队列中已完成标注的 Trace 数（COMPLETED）。
        :type completed_count: int (optional)

        :param normalized_score_avg: normalized_score_avg field
        :type normalized_score_avg: float (optional)

        :param score_config_statistics: 队列中各评分项的得分统计，按 scoreConfigIds 顺序返回，不受分页和筛选条件影响。
        :type score_config_statistics: List[AnnotationScoreStatistic] (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.queue_id = queue_id
        self.name = name
        self.description = description
        self.score_config_ids = score_config_ids
        self.required_score_config_ids = required_score_config_ids
        self.reason_enabled_score_config_ids = reason_enabled_score_config_ids
        self.reason_required_score_config_ids = reason_required_score_config_ids
        self.pending_count = pending_count
        self.completed_count = completed_count
        self.normalized_score_avg = normalized_score_avg
        self.score_config_statistics = score_config_statistics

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
        if self.pending_count is not None:
            result['pendingCount'] = self.pending_count
        if self.completed_count is not None:
            result['completedCount'] = self.completed_count
        if self.normalized_score_avg is not None:
            result['normalizedScoreAvg'] = self.normalized_score_avg
        if self.score_config_statistics is not None:
            result['scoreConfigStatistics'] = [i.to_dict() for i in self.score_config_statistics]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeAnnotationQueueResponse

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
        if m.get('pendingCount') is not None:
            self.pending_count = m.get('pendingCount')
        if m.get('completedCount') is not None:
            self.completed_count = m.get('completedCount')
        if m.get('normalizedScoreAvg') is not None:
            self.normalized_score_avg = m.get('normalizedScoreAvg')
        if m.get('scoreConfigStatistics') is not None:
            self.score_config_statistics = [
                AnnotationScoreStatistic().from_dict(i) for i in m.get('scoreConfigStatistics')
            ]
        return self
