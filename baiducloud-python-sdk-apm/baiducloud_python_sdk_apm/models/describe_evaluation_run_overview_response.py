"""
Response model for DescribeEvaluationRunOverviewResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.eval_overview_statistics import EvalOverviewStatistics
from baiducloud_python_sdk_apm.models.eval_evaluator_statistics import EvalEvaluatorStatistics


class DescribeEvaluationRunOverviewResponse(BceResponse):
    """
    DescribeEvaluationRunOverviewResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        evaluation_run_id=None,
        evaluation_strategy_id=None,
        overview=None,
        evaluator_statistics=None,
        incomplete=None,
    ):
        """
        Initialize DescribeEvaluationRunOverviewResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param evaluation_run_id: 评估任务ID及其所属策略。
        :type evaluation_run_id: str (optional)

        :param evaluation_strategy_id: 评估策略 ID。
        :type evaluation_strategy_id: str (optional)

        :param overview: overview field
        :type overview: EvalOverviewStatistics (optional)

        :param evaluator_statistics: 各评估器表现，按评估器维度聚合，按evaluatorId升序。
        :type evaluator_statistics: List[EvalEvaluatorStatistics] (optional)

        :param incomplete: incomplete field
        :type incomplete: bool (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.evaluation_run_id = evaluation_run_id
        self.evaluation_strategy_id = evaluation_strategy_id
        self.overview = overview
        self.evaluator_statistics = evaluator_statistics
        self.incomplete = incomplete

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
        if self.evaluation_run_id is not None:
            result['evaluationRunId'] = self.evaluation_run_id
        if self.evaluation_strategy_id is not None:
            result['evaluationStrategyId'] = self.evaluation_strategy_id
        if self.overview is not None:
            result['overview'] = self.overview.to_dict()
        if self.evaluator_statistics is not None:
            result['evaluatorStatistics'] = [i.to_dict() for i in self.evaluator_statistics]
        if self.incomplete is not None:
            result['incomplete'] = self.incomplete
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeEvaluationRunOverviewResponse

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
        if m.get('evaluationRunId') is not None:
            self.evaluation_run_id = m.get('evaluationRunId')
        if m.get('evaluationStrategyId') is not None:
            self.evaluation_strategy_id = m.get('evaluationStrategyId')
        if m.get('overview') is not None:
            self.overview = EvalOverviewStatistics().from_dict(m.get('overview'))
        if m.get('evaluatorStatistics') is not None:
            self.evaluator_statistics = [EvalEvaluatorStatistics().from_dict(i) for i in m.get('evaluatorStatistics')]
        if m.get('incomplete') is not None:
            self.incomplete = m.get('incomplete')
        return self
