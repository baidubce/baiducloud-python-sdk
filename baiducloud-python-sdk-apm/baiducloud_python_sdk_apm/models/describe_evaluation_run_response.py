"""
Response model for DescribeEvaluationRunResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.eval_run_llm_api import EvalRunLlmApi
from baiducloud_python_sdk_apm.models.eval_run_evaluator_summary import EvalRunEvaluatorSummary
from baiducloud_python_sdk_apm.models.eval_run_mode import EvalRunMode


class DescribeEvaluationRunResponse(BceResponse):
    """
    DescribeEvaluationRunResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        id=None,
        name=None,
        llm_api_id=None,
        llm_api=None,
        evaluation_strategy_id=None,
        evaluation_strategy_name=None,
        created_timestamp=None,
        begin_timestamp=None,
        end_timestamp=None,
        state=None,
        state_reason=None,
        total_count=None,
        success_count=None,
        failed_count=None,
        data_count=None,
        normalized_score_avg=None,
        token_count_sum=None,
        token_count_avg=None,
        duration_ms_sum=None,
        duration_ms_avg=None,
        evaluator_summaries=None,
        run_strategy=None,
    ):
        """
        Initialize DescribeEvaluationRunResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param id: 评估任务 ID。
        :type id: str (optional)

        :param name: 任务自身名称，与策略名称独立。
        :type name: str (optional)

        :param llm_api_id: 任务创建时选择的判定模型。
        :type llm_api_id: str (optional)

        :param llm_api: llm_api field
        :type llm_api: EvalRunLlmApi (optional)

        :param evaluation_strategy_id: 策略ID。
        :type evaluation_strategy_id: str (optional)

        :param evaluation_strategy_name: 策略当前名称，策略已删除时为空。
        :type evaluation_strategy_name: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param begin_timestamp: 运行开始时间，UTC时间。
        :type begin_timestamp: str (optional)

        :param end_timestamp: 运行结束时间，UTC时间，未结束时不返回。
        :type end_timestamp: str (optional)

        :param state: state field
        :type state: str (optional)

        :param state_reason: 处于当前状态的原因。
        :type state_reason: str (optional)

        :param total_count: 统计数据 已评估总数 = successCount + failedCount。
        :type total_count: int (optional)

        :param success_count: 成功评估数。
        :type success_count: int (optional)

        :param failed_count: 失败评估数。
        :type failed_count: int (optional)

        :param data_count: 评估样本数。
        :type data_count: int (optional)

        :param normalized_score_avg: 成功的 NUMBER 评分的归一化平均值，取值为 0 到 1。没有可计分的样本时可省略。
        :type normalized_score_avg: float (optional)

        :param token_count_sum: 消耗token总数（输入 + 输出）。
        :type token_count_sum: int (optional)

        :param token_count_avg: = tokenCountSum / totalCount。
        :type token_count_avg: float (optional)

        :param duration_ms_sum: 评估耗时总和，单位为毫秒。
        :type duration_ms_sum: int (optional)

        :param duration_ms_avg: = durationMsSum / totalCount。
        :type duration_ms_avg: float (optional)

        :param evaluator_summaries: 按评估器的统计，每个产出过结果的评估器一项。还没有结果时返回[]。
        :type evaluator_summaries: List[EvalRunEvaluatorSummary] (optional)

        :param run_strategy: run_strategy field
        :type run_strategy: EvalRunMode (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.id = id
        self.name = name
        self.llm_api_id = llm_api_id
        self.llm_api = llm_api
        self.evaluation_strategy_id = evaluation_strategy_id
        self.evaluation_strategy_name = evaluation_strategy_name
        self.created_timestamp = created_timestamp
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp
        self.state = state
        self.state_reason = state_reason
        self.total_count = total_count
        self.success_count = success_count
        self.failed_count = failed_count
        self.data_count = data_count
        self.normalized_score_avg = normalized_score_avg
        self.token_count_sum = token_count_sum
        self.token_count_avg = token_count_avg
        self.duration_ms_sum = duration_ms_sum
        self.duration_ms_avg = duration_ms_avg
        self.evaluator_summaries = evaluator_summaries
        self.run_strategy = run_strategy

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
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.llm_api_id is not None:
            result['llmApiId'] = self.llm_api_id
        if self.llm_api is not None:
            result['llmApi'] = self.llm_api.to_dict()
        if self.evaluation_strategy_id is not None:
            result['evaluationStrategyId'] = self.evaluation_strategy_id
        if self.evaluation_strategy_name is not None:
            result['evaluationStrategyName'] = self.evaluation_strategy_name
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.state is not None:
            result['state'] = self.state
        if self.state_reason is not None:
            result['stateReason'] = self.state_reason
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.success_count is not None:
            result['successCount'] = self.success_count
        if self.failed_count is not None:
            result['failedCount'] = self.failed_count
        if self.data_count is not None:
            result['dataCount'] = self.data_count
        if self.normalized_score_avg is not None:
            result['normalizedScoreAvg'] = self.normalized_score_avg
        if self.token_count_sum is not None:
            result['tokenCountSum'] = self.token_count_sum
        if self.token_count_avg is not None:
            result['tokenCountAvg'] = self.token_count_avg
        if self.duration_ms_sum is not None:
            result['durationMsSum'] = self.duration_ms_sum
        if self.duration_ms_avg is not None:
            result['durationMsAvg'] = self.duration_ms_avg
        if self.evaluator_summaries is not None:
            result['evaluatorSummaries'] = [i.to_dict() for i in self.evaluator_summaries]
        if self.run_strategy is not None:
            result['runStrategy'] = self.run_strategy.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeEvaluationRunResponse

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
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('llmApiId') is not None:
            self.llm_api_id = m.get('llmApiId')
        if m.get('llmApi') is not None:
            self.llm_api = EvalRunLlmApi().from_dict(m.get('llmApi'))
        if m.get('evaluationStrategyId') is not None:
            self.evaluation_strategy_id = m.get('evaluationStrategyId')
        if m.get('evaluationStrategyName') is not None:
            self.evaluation_strategy_name = m.get('evaluationStrategyName')
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('stateReason') is not None:
            self.state_reason = m.get('stateReason')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('successCount') is not None:
            self.success_count = m.get('successCount')
        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')
        if m.get('dataCount') is not None:
            self.data_count = m.get('dataCount')
        if m.get('normalizedScoreAvg') is not None:
            self.normalized_score_avg = m.get('normalizedScoreAvg')
        if m.get('tokenCountSum') is not None:
            self.token_count_sum = m.get('tokenCountSum')
        if m.get('tokenCountAvg') is not None:
            self.token_count_avg = m.get('tokenCountAvg')
        if m.get('durationMsSum') is not None:
            self.duration_ms_sum = m.get('durationMsSum')
        if m.get('durationMsAvg') is not None:
            self.duration_ms_avg = m.get('durationMsAvg')
        if m.get('evaluatorSummaries') is not None:
            self.evaluator_summaries = [EvalRunEvaluatorSummary().from_dict(i) for i in m.get('evaluatorSummaries')]
        if m.get('runStrategy') is not None:
            self.run_strategy = EvalRunMode().from_dict(m.get('runStrategy'))
        return self
