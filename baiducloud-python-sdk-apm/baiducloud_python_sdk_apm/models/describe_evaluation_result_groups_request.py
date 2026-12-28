"""
Request entity for DescribeEvaluationResultGroupsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeEvaluationResultGroupsRequest(AbstractModel):
    """
    Request entity for DescribeEvaluationResultGroupsRequest operation.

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
        min_normalized_score_avg=None,
        max_normalized_score_avg=None,
        page_no=None,
        page_size=None,
    ):
        """
        Initialize DescribeEvaluationResultGroupsRequest request entity.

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

        :param state: state parameter
        :type state: str (optional)

        :param begin_timestamp: 开始时间，Unix 毫秒时间戳。
        :type begin_timestamp: int (required)

        :param end_timestamp: 结束时间，Unix 毫秒时间戳。
        :type end_timestamp: int (required)

        :param min_normalized_score: min_normalized_score parameter
        :type min_normalized_score: float (optional)

        :param max_normalized_score: 归一化得分上限，包含边界，取值范围为 0 到 1。
        :type max_normalized_score: float (optional)

        :param min_normalized_score_avg: min_normalized_score_avg parameter
        :type min_normalized_score_avg: float (optional)

        :param max_normalized_score_avg: 归一化平均分上限，包含边界，取值范围为 0 到 1。
        :type max_normalized_score_avg: float (optional)

        :param page_no: 分页作用于外层数据 页码，从1开始计数，默认值为1。
        :type page_no: int (optional)

        :param page_size: 每页数量，取值[1, 100]，默认值为20。
        :type page_size: int (optional)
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
        self.min_normalized_score_avg = min_normalized_score_avg
        self.max_normalized_score_avg = max_normalized_score_avg
        self.page_no = page_no
        self.page_size = page_size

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
        if self.min_normalized_score_avg is not None:
            result['minNormalizedScoreAvg'] = self.min_normalized_score_avg
        if self.max_normalized_score_avg is not None:
            result['maxNormalizedScoreAvg'] = self.max_normalized_score_avg
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeEvaluationResultGroupsRequest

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
        if m.get('minNormalizedScoreAvg') is not None:
            self.min_normalized_score_avg = m.get('minNormalizedScoreAvg')
        if m.get('maxNormalizedScoreAvg') is not None:
            self.max_normalized_score_avg = m.get('maxNormalizedScoreAvg')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
