"""
ComparedExperimentRun information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.experiment_evaluator_score import ExperimentEvaluatorScore


class ComparedExperimentRun(AbstractModel):
    """
    ComparedExperimentRun
    """

    def __init__(
        self,
        id=None,
        name=None,
        state=None,
        output=None,
        input_tokens=None,
        output_tokens=None,
        ttft=None,
        evaluation_normalized_score=None,
        begin_timestamp=None,
        end_timestamp=None,
        evaluation_results=None,
        trace_id=None,
    ):
        """
        Initialize ComparedExperimentRun instance.

        :param id: 实验记录 ID。
        :type id: str (optional)

        :param name: 实验记录名称。
        :type name: str (optional)

        :param state: 实验状态，可选项为 SUCCESS - 成功 FAILED - 失败。
        :type state: str (optional)

        :param output: 实验输出。
        :type output: str (optional)

        :param input_tokens: 输入token数。
        :type input_tokens: int (optional)

        :param output_tokens: 输出token数。
        :type output_tokens: int (optional)

        :param ttft: 大模型TTFT，单位为秒。
        :type ttft: float (optional)

        :param evaluation_normalized_score: 总归一化得分。
        :type evaluation_normalized_score: float (optional)

        :param begin_timestamp: 开始时间，Unix 毫秒时间戳。
        :type begin_timestamp: int (optional)

        :param end_timestamp: 结束时间，Unix 毫秒时间戳。
        :type end_timestamp: int (optional)

        :param evaluation_results: 评估结果。
        :type evaluation_results: List[ExperimentEvaluatorScore] (optional)

        :param trace_id: 链路 ID。
        :type trace_id: str (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.state = state
        self.output = output
        self.input_tokens = input_tokens
        self.output_tokens = output_tokens
        self.ttft = ttft
        self.evaluation_normalized_score = evaluation_normalized_score
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp
        self.evaluation_results = evaluation_results
        self.trace_id = trace_id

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
        if self.name is not None:
            result['name'] = self.name
        if self.state is not None:
            result['state'] = self.state
        if self.output is not None:
            result['output'] = self.output
        if self.input_tokens is not None:
            result['inputTokens'] = self.input_tokens
        if self.output_tokens is not None:
            result['outputTokens'] = self.output_tokens
        if self.ttft is not None:
            result['ttft'] = self.ttft
        if self.evaluation_normalized_score is not None:
            result['evaluationNormalizedScore'] = self.evaluation_normalized_score
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.evaluation_results is not None:
            result['evaluationResults'] = [i.to_dict() for i in self.evaluation_results]
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ComparedExperimentRun

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('output') is not None:
            self.output = m.get('output')
        if m.get('inputTokens') is not None:
            self.input_tokens = m.get('inputTokens')
        if m.get('outputTokens') is not None:
            self.output_tokens = m.get('outputTokens')
        if m.get('ttft') is not None:
            self.ttft = m.get('ttft')
        if m.get('evaluationNormalizedScore') is not None:
            self.evaluation_normalized_score = m.get('evaluationNormalizedScore')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('evaluationResults') is not None:
            self.evaluation_results = [ExperimentEvaluatorScore().from_dict(i) for i in m.get('evaluationResults')]
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        return self
