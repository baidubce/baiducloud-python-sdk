"""
EvaluationResult information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvaluationResult(AbstractModel):
    """
    EvaluationResult
    """

    def __init__(
        self,
        id=None,
        evaluator_id=None,
        evaluator_name=None,
        session_id=None,
        service=None,
        state=None,
        state_reason=None,
        score_type=None,
        score=None,
        normalized_score=None,
        score_values=None,
        duration_ms=None,
        input_token_count=None,
        output_token_count=None,
        total_token_count=None,
        method=None,
        model_name=None,
        started_timestamp=None,
        finished_timestamp=None,
        trace_id=None,
        dataset_record_id=None,
    ):
        """
        Initialize EvaluationResult instance.

        :param id: 评估结果 ID。
        :type id: str (optional)

        :param evaluator_id: 评估器ID。
        :type evaluator_id: str (optional)

        :param evaluator_name: 评估器名称。
        :type evaluator_name: str (optional)

        :param session_id: session_id attribute
        :type session_id: str (optional)

        :param service: 评估对象，即被评估的应用名。
        :type service: str (optional)

        :param state: 评估状态。
        :type state: str (optional)

        :param state_reason: 处于当前状态的原因。
        :type state_reason: str (optional)

        :param score_type: 得分类型。NUMBER 为数值，BOOLEAN 为布尔，ENUM 为枚举。
        :type score_type: str (optional)

        :param score: 原始得分，仅评估成功且评分类型为 NUMBER 时返回。
        :type score: float (optional)

        :param normalized_score: 归一化得分，仅评估成功且评分类型为 NUMBER 时返回。
        :type normalized_score: float (optional)

        :param score_values: 评分结果字符串列表，执行失败时为空数组。
        :type score_values: List[str] (optional)

        :param duration_ms: 评估耗时，单位为毫秒。
        :type duration_ms: int (optional)

        :param input_token_count: 输入token数。
        :type input_token_count: int (optional)

        :param output_token_count: 输出token数。
        :type output_token_count: int (optional)

        :param total_token_count: token总数。
        :type total_token_count: int (optional)

        :param method: method attribute
        :type method: str (optional)

        :param model_name: 模型名称。
        :type model_name: str (optional)

        :param started_timestamp: 评估开始时间，单位为毫秒时间戳。
        :type started_timestamp: int (optional)

        :param finished_timestamp: 评估结束时间，单位为毫秒时间戳。
        :type finished_timestamp: int (optional)

        :param trace_id: 链路 ID。
        :type trace_id: str (optional)

        :param dataset_record_id: 数据集记录 ID，按单个 ID 精确匹配。
        :type dataset_record_id: str (optional)
        """
        super().__init__()
        self.id = id
        self.evaluator_id = evaluator_id
        self.evaluator_name = evaluator_name
        self.session_id = session_id
        self.service = service
        self.state = state
        self.state_reason = state_reason
        self.score_type = score_type
        self.score = score
        self.normalized_score = normalized_score
        self.score_values = score_values
        self.duration_ms = duration_ms
        self.input_token_count = input_token_count
        self.output_token_count = output_token_count
        self.total_token_count = total_token_count
        self.method = method
        self.model_name = model_name
        self.started_timestamp = started_timestamp
        self.finished_timestamp = finished_timestamp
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
        if self.id is not None:
            result['id'] = self.id
        if self.evaluator_id is not None:
            result['evaluatorId'] = self.evaluator_id
        if self.evaluator_name is not None:
            result['evaluatorName'] = self.evaluator_name
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.service is not None:
            result['service'] = self.service
        if self.state is not None:
            result['state'] = self.state
        if self.state_reason is not None:
            result['stateReason'] = self.state_reason
        if self.score_type is not None:
            result['scoreType'] = self.score_type
        if self.score is not None:
            result['score'] = self.score
        if self.normalized_score is not None:
            result['normalizedScore'] = self.normalized_score
        if self.score_values is not None:
            result['scoreValues'] = self.score_values
        if self.duration_ms is not None:
            result['durationMs'] = self.duration_ms
        if self.input_token_count is not None:
            result['inputTokenCount'] = self.input_token_count
        if self.output_token_count is not None:
            result['outputTokenCount'] = self.output_token_count
        if self.total_token_count is not None:
            result['totalTokenCount'] = self.total_token_count
        if self.method is not None:
            result['method'] = self.method
        if self.model_name is not None:
            result['modelName'] = self.model_name
        if self.started_timestamp is not None:
            result['startedTimestamp'] = self.started_timestamp
        if self.finished_timestamp is not None:
            result['finishedTimestamp'] = self.finished_timestamp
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
        :rtype: EvaluationResult

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('evaluatorId') is not None:
            self.evaluator_id = m.get('evaluatorId')
        if m.get('evaluatorName') is not None:
            self.evaluator_name = m.get('evaluatorName')
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('service') is not None:
            self.service = m.get('service')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('stateReason') is not None:
            self.state_reason = m.get('stateReason')
        if m.get('scoreType') is not None:
            self.score_type = m.get('scoreType')
        if m.get('score') is not None:
            self.score = m.get('score')
        if m.get('normalizedScore') is not None:
            self.normalized_score = m.get('normalizedScore')
        if m.get('scoreValues') is not None:
            self.score_values = m.get('scoreValues')
        if m.get('durationMs') is not None:
            self.duration_ms = m.get('durationMs')
        if m.get('inputTokenCount') is not None:
            self.input_token_count = m.get('inputTokenCount')
        if m.get('outputTokenCount') is not None:
            self.output_token_count = m.get('outputTokenCount')
        if m.get('totalTokenCount') is not None:
            self.total_token_count = m.get('totalTokenCount')
        if m.get('method') is not None:
            self.method = m.get('method')
        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')
        if m.get('startedTimestamp') is not None:
            self.started_timestamp = m.get('startedTimestamp')
        if m.get('finishedTimestamp') is not None:
            self.finished_timestamp = m.get('finishedTimestamp')
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        if m.get('datasetRecordId') is not None:
            self.dataset_record_id = m.get('datasetRecordId')
        return self
