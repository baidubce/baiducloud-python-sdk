"""
Request entity for DescribeEvaluationResultsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeEvaluationResultsRequest(AbstractModel):
    """
    Request entity for DescribeEvaluationResultsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        evaluation_run_id,
        begin_timestamp,
        end_timestamp,
        service=None,
        evaluator_name=None,
        session_id=None,
        trace_id=None,
        dataset_record_id=None,
        data_input=None,
        score_values=None,
        state=None,
        min_normalized_score=None,
        max_normalized_score=None,
        limit=None,
        marker=None,
    ):
        """
        Initialize DescribeEvaluationResultsRequest request entity.

        :param evaluation_run_id: 评估任务ID，仅查询此任务内的结果。
        :type evaluation_run_id: str (required)

        :param service: 以下筛选条件均为选填，按整串精确匹配，多个条件之间为「且」 评估对象，即被评估的应用名。
        :type service: str (optional)

        :param evaluator_name: 评估器名称。
        :type evaluator_name: str (optional)

        :param session_id: 目标会话ID。
        :type session_id: str (optional)

        :param trace_id: 目标链路ID。
        :type trace_id: str (optional)

        :param dataset_record_id: 数据集记录ID，数据来源为数据集时可用，按单个ID精确匹配。
        :type dataset_record_id: str (optional)

        :param data_input: 被评估数据的输入。
        :type data_input: str (optional)

        :param score_values: score_values parameter
        :type score_values: List[str] (optional)

        :param state: 评估状态，可选项为 SUCCESS - 成功 FAILED - 失败。
        :type state: str (optional)

        :param begin_timestamp: 开始时间，Unix 毫秒时间戳。
        :type begin_timestamp: int (required)

        :param end_timestamp: 结束时间，Unix 毫秒时间戳。
        :type end_timestamp: int (required)

        :param min_normalized_score: min_normalized_score parameter
        :type min_normalized_score: float (optional)

        :param max_normalized_score: 归一化得分上限，包含边界，取值范围为 0 到 1。
        :type max_normalized_score: float (optional)

        :param limit: 每页数量，取值[1, 100]，默认值为20。
        :type limit: int (optional)

        :param marker: 翻页游标，首次请求可省略，后续请求原样传入上一页的 nextMarker。
        :type marker: str (optional)
        """
        super().__init__()
        self.evaluation_run_id = evaluation_run_id
        self.service = service
        self.evaluator_name = evaluator_name
        self.session_id = session_id
        self.trace_id = trace_id
        self.dataset_record_id = dataset_record_id
        self.data_input = data_input
        self.score_values = score_values
        self.state = state
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp
        self.min_normalized_score = min_normalized_score
        self.max_normalized_score = max_normalized_score
        self.limit = limit
        self.marker = marker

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
        if self.evaluation_run_id is not None:
            result['evaluationRunId'] = self.evaluation_run_id
        if self.service is not None:
            result['service'] = self.service
        if self.evaluator_name is not None:
            result['evaluatorName'] = self.evaluator_name
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        if self.dataset_record_id is not None:
            result['datasetRecordId'] = self.dataset_record_id
        if self.data_input is not None:
            result['dataInput'] = self.data_input
        if self.score_values is not None:
            result['scoreValues'] = self.score_values
        if self.state is not None:
            result['state'] = self.state
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.min_normalized_score is not None:
            result['minNormalizedScore'] = self.min_normalized_score
        if self.max_normalized_score is not None:
            result['maxNormalizedScore'] = self.max_normalized_score
        if self.limit is not None:
            result['limit'] = self.limit
        if self.marker is not None:
            result['marker'] = self.marker
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeEvaluationResultsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('evaluationRunId') is not None:
            self.evaluation_run_id = m.get('evaluationRunId')
        if m.get('service') is not None:
            self.service = m.get('service')
        if m.get('evaluatorName') is not None:
            self.evaluator_name = m.get('evaluatorName')
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        if m.get('datasetRecordId') is not None:
            self.dataset_record_id = m.get('datasetRecordId')
        if m.get('dataInput') is not None:
            self.data_input = m.get('dataInput')
        if m.get('scoreValues') is not None:
            self.score_values = m.get('scoreValues')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('minNormalizedScore') is not None:
            self.min_normalized_score = m.get('minNormalizedScore')
        if m.get('maxNormalizedScore') is not None:
            self.max_normalized_score = m.get('maxNormalizedScore')
        if m.get('limit') is not None:
            self.limit = m.get('limit')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        return self
