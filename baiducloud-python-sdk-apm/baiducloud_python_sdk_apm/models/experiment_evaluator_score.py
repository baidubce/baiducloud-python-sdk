"""
ExperimentEvaluatorScore information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.eval_score_distribution_item import EvalScoreDistributionItem


class ExperimentEvaluatorScore(AbstractModel):
    """
    ExperimentEvaluatorScore
    """

    def __init__(
        self,
        evaluator_id=None,
        evaluator_name=None,
        score_type=None,
        normalized_score=None,
        score_distribution=None,
        score=None,
        score_values=None,
        state_reason=None,
    ):
        """
        Initialize ExperimentEvaluatorScore instance.

        :param evaluator_id: 评估器ID。
        :type evaluator_id: str (optional)

        :param evaluator_name: 评估器名称。
        :type evaluator_name: str (optional)

        :param score_type: NUMBER / BOOLEAN / ENUM。
        :type score_type: str (optional)

        :param normalized_score: NUMBER 的归一化平均分。
        :type normalized_score: float (optional)

        :param score_distribution: 评分分布。数值评分按区间统计，枚举和布尔按值统计。
        :type score_distribution: List[EvalScoreDistributionItem] (optional)

        :param score: 原始得分，仅 NUMBER 评估成功时返回。
        :type score: float (optional)

        :param score_values: 得分取值。失败时为空数组。
        :type score_values: List[str] (optional)

        :param state_reason: 处于当前状态的原因，评估失败时为失败原因。
        :type state_reason: str (optional)
        """
        super().__init__()
        self.evaluator_id = evaluator_id
        self.evaluator_name = evaluator_name
        self.score_type = score_type
        self.normalized_score = normalized_score
        self.score_distribution = score_distribution
        self.score = score
        self.score_values = score_values
        self.state_reason = state_reason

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
        if self.evaluator_id is not None:
            result['evaluatorId'] = self.evaluator_id
        if self.evaluator_name is not None:
            result['evaluatorName'] = self.evaluator_name
        if self.score_type is not None:
            result['scoreType'] = self.score_type
        if self.normalized_score is not None:
            result['normalizedScore'] = self.normalized_score
        if self.score_distribution is not None:
            result['scoreDistribution'] = [i.to_dict() for i in self.score_distribution]
        if self.score is not None:
            result['score'] = self.score
        if self.score_values is not None:
            result['scoreValues'] = self.score_values
        if self.state_reason is not None:
            result['stateReason'] = self.state_reason
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentEvaluatorScore

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('evaluatorId') is not None:
            self.evaluator_id = m.get('evaluatorId')
        if m.get('evaluatorName') is not None:
            self.evaluator_name = m.get('evaluatorName')
        if m.get('scoreType') is not None:
            self.score_type = m.get('scoreType')
        if m.get('normalizedScore') is not None:
            self.normalized_score = m.get('normalizedScore')
        if m.get('scoreDistribution') is not None:
            self.score_distribution = [EvalScoreDistributionItem().from_dict(i) for i in m.get('scoreDistribution')]
        if m.get('score') is not None:
            self.score = m.get('score')
        if m.get('scoreValues') is not None:
            self.score_values = m.get('scoreValues')
        if m.get('stateReason') is not None:
            self.state_reason = m.get('stateReason')
        return self
