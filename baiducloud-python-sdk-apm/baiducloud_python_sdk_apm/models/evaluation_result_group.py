"""
EvaluationResultGroup information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.evaluation_result import EvaluationResult


class EvaluationResultGroup(AbstractModel):
    """
    EvaluationResultGroup
    """

    def __init__(
        self,
        session_id=None,
        service=None,
        normalized_score_avg=None,
        total_count=None,
        success_count=None,
        failed_count=None,
        data_timestamp=None,
        evaluation_results=None,
        trace_id=None,
        dataset_record_id=None,
    ):
        """
        Initialize EvaluationResultGroup instance.

        :param session_id: session_id attribute
        :type session_id: str (optional)

        :param service: 评估对象，即被评估的应用名。
        :type service: str (optional)

        :param normalized_score_avg: 成功的 NUMBER 评分的归一化平均值，取值为 0 到 1。没有可计分的样本时可省略。
        :type normalized_score_avg: float (optional)

        :param total_count: 该条数据上的评估结果数量统计 评估结果总数 = 成功 + 失败。
        :type total_count: int (optional)

        :param success_count: 成功数。
        :type success_count: int (optional)

        :param failed_count: 失败数。
        :type failed_count: int (optional)

        :param data_timestamp: 被评估数据自身的时间，单位为毫秒时间戳。跨多次运行合并时取最大值。
        :type data_timestamp: int (optional)

        :param evaluation_results: 该条数据上的评估结果，列表项结构与5.3一致。
        :type evaluation_results: List[EvaluationResult] (optional)

        :param trace_id: 链路 ID。
        :type trace_id: str (optional)

        :param dataset_record_id: 数据集记录 ID，按单个 ID 精确匹配。
        :type dataset_record_id: str (optional)
        """
        super().__init__()
        self.session_id = session_id
        self.service = service
        self.normalized_score_avg = normalized_score_avg
        self.total_count = total_count
        self.success_count = success_count
        self.failed_count = failed_count
        self.data_timestamp = data_timestamp
        self.evaluation_results = evaluation_results
        self.trace_id = trace_id
        self.dataset_record_id = dataset_record_id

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
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.service is not None:
            result['service'] = self.service
        if self.normalized_score_avg is not None:
            result['normalizedScoreAvg'] = self.normalized_score_avg
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.success_count is not None:
            result['successCount'] = self.success_count
        if self.failed_count is not None:
            result['failedCount'] = self.failed_count
        if self.data_timestamp is not None:
            result['dataTimestamp'] = self.data_timestamp
        if self.evaluation_results is not None:
            result['evaluationResults'] = [i.to_dict() for i in self.evaluation_results]
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        if self.dataset_record_id is not None:
            result['datasetRecordId'] = self.dataset_record_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvaluationResultGroup

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('service') is not None:
            self.service = m.get('service')
        if m.get('normalizedScoreAvg') is not None:
            self.normalized_score_avg = m.get('normalizedScoreAvg')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('successCount') is not None:
            self.success_count = m.get('successCount')
        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')
        if m.get('dataTimestamp') is not None:
            self.data_timestamp = m.get('dataTimestamp')
        if m.get('evaluationResults') is not None:
            self.evaluation_results = [EvaluationResult().from_dict(i) for i in m.get('evaluationResults')]
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        if m.get('datasetRecordId') is not None:
            self.dataset_record_id = m.get('datasetRecordId')
        return self
