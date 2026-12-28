"""
Response model for DescribeEvaluationResultResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.eval_result_metadata import EvalResultMetadata
from baiducloud_python_sdk_apm.models.eval_result_parameter import EvalResultParameter
from baiducloud_python_sdk_apm.models.eval_result_output import EvalResultOutput
from baiducloud_python_sdk_apm.models.eval_result_execution_detail import EvalResultExecutionDetail


class DescribeEvaluationResultResponse(BceResponse):
    """
    DescribeEvaluationResultResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        id=None,
        evaluation_run_id=None,
        evaluation_strategy_id=None,
        evaluator_id=None,
        evaluator_name=None,
        state=None,
        state_reason=None,
        score_type=None,
        score=None,
        normalized_score=None,
        score_values=None,
        metadata=None,
        parameters=None,
        prompt=None,
        output=None,
        execution=None,
    ):
        """
        Initialize DescribeEvaluationResultResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param id: 评估结果 ID。
        :type id: str (optional)

        :param evaluation_run_id: 归属评估任务ID。
        :type evaluation_run_id: str (optional)

        :param evaluation_strategy_id: 归属评估策略ID。
        :type evaluation_strategy_id: str (optional)

        :param evaluator_id: 评估器ID。
        :type evaluator_id: str (optional)

        :param evaluator_name: 评估器名称。
        :type evaluator_name: str (optional)

        :param state: 评估状态，可选项为 SUCCESS - 成功 FAILED - 失败。
        :type state: str (optional)

        :param state_reason: 处于当前状态的原因，评估失败时为失败原因。
        :type state_reason: str (optional)

        :param score_type: 得分类型。NUMBER 为数值，BOOLEAN 为布尔，ENUM 为枚举。
        :type score_type: str (optional)

        :param score: 原始得分，仅评估成功且评分类型为 NUMBER 时返回。
        :type score: float (optional)

        :param normalized_score: 归一化得分，仅评估成功且评分类型为 NUMBER 时返回。
        :type normalized_score: float (optional)

        :param score_values: 评分结果字符串列表，执行失败时为空数组。
        :type score_values: List[str] (optional)

        :param metadata: Evaluation data from the JSON body, exposed as evaluation_metadata.
        :type metadata: EvalResultMetadata (optional)

        :param parameters: 本次执行实际使用的参数与取值。策略详情展示查询时的有效绑定，见3.4。
        :type parameters: List[EvalResultParameter] (optional)

        :param prompt: 渲染后的完整Prompt，参数替换后的最终文本。
        :type prompt: str (optional)

        :param output: output field
        :type output: EvalResultOutput (optional)

        :param execution: execution field
        :type execution: EvalResultExecutionDetail (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.id = id
        self.evaluation_run_id = evaluation_run_id
        self.evaluation_strategy_id = evaluation_strategy_id
        self.evaluator_id = evaluator_id
        self.evaluator_name = evaluator_name
        self.state = state
        self.state_reason = state_reason
        self.score_type = score_type
        self.score = score
        self.normalized_score = normalized_score
        self.score_values = score_values
        self.evaluation_metadata = metadata
        self.parameters = parameters
        self.prompt = prompt
        self.output = output
        self.execution = execution

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Only business metadata belongs in the JSON body. HTTP headers stay in self.metadata.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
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
        if self.evaluation_run_id is not None:
            result['evaluationRunId'] = self.evaluation_run_id
        if self.evaluation_strategy_id is not None:
            result['evaluationStrategyId'] = self.evaluation_strategy_id
        if self.evaluator_id is not None:
            result['evaluatorId'] = self.evaluator_id
        if self.evaluator_name is not None:
            result['evaluatorName'] = self.evaluator_name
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
        if self.evaluation_metadata is not None:
            result['metadata'] = self.evaluation_metadata.to_dict()
        if self.parameters is not None:
            result['parameters'] = [i.to_dict() for i in self.parameters]
        if self.prompt is not None:
            result['prompt'] = self.prompt
        if self.output is not None:
            result['output'] = self.output.to_dict()
        if self.execution is not None:
            result['execution'] = self.execution.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeEvaluationResultResponse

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
        if m.get('evaluationRunId') is not None:
            self.evaluation_run_id = m.get('evaluationRunId')
        if m.get('evaluationStrategyId') is not None:
            self.evaluation_strategy_id = m.get('evaluationStrategyId')
        if m.get('evaluatorId') is not None:
            self.evaluator_id = m.get('evaluatorId')
        if m.get('evaluatorName') is not None:
            self.evaluator_name = m.get('evaluatorName')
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
        metadata = m.get('metadata')
        self.evaluation_metadata = EvalResultMetadata().from_dict(metadata) if metadata is not None else None
        if m.get('parameters') is not None:
            self.parameters = [EvalResultParameter().from_dict(i) for i in m.get('parameters')]
        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')
        if m.get('output') is not None:
            self.output = EvalResultOutput().from_dict(m.get('output'))
        if m.get('execution') is not None:
            self.execution = EvalResultExecutionDetail().from_dict(m.get('execution'))
        return self
