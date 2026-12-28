"""
EvalEvaluatorStatistics information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.eval_score_range import EvalScoreRange

from baiducloud_python_sdk_apm.models.eval_score_distribution_item import EvalScoreDistributionItem


class EvalEvaluatorStatistics(AbstractModel):
    """
    EvalEvaluatorStatistics
    """

    def __init__(
        self,
        evaluator_id=None,
        evaluator_name=None,
        method=None,
        total_count=None,
        success_count=None,
        failed_count=None,
        success_rate=None,
        score_type=None,
        score_range=None,
        score_avg=None,
        normalized_score_avg=None,
        duration_ms_avg=None,
        input_token_count_sum=None,
        output_token_count_sum=None,
        score_distribution=None,
    ):
        """
        Initialize EvalEvaluatorStatistics instance.

        :param evaluator_id: 评估器ID。
        :type evaluator_id: str (optional)

        :param evaluator_name: 评估器名称。
        :type evaluator_name: str (optional)

        :param method: method attribute
        :type method: str (optional)

        :param total_count: 评估次数 = 成功次数 + 失败次数。
        :type total_count: int (optional)

        :param success_count: 评估成功次数。
        :type success_count: int (optional)

        :param failed_count: 评估失败次数。
        :type failed_count: int (optional)

        :param success_rate: 评估成功率，取值[0, 1]，评估次数为0时返回0。
        :type success_rate: float (optional)

        :param score_type: 得分类型。NUMBER 为数值，BOOLEAN 为布尔，ENUM 为枚举。
        :type score_type: str (optional)

        :param score_range: score_range attribute
        :type score_range: EvalScoreRange (optional)

        :param score_avg: score_avg attribute
        :type score_avg: float (optional)

        :param normalized_score_avg: 成功的 NUMBER 评分的归一化平均值，取值为 0 到 1。没有可计分的样本时可省略。
        :type normalized_score_avg: float (optional)

        :param duration_ms_avg: duration_ms_avg attribute
        :type duration_ms_avg: float (optional)

        :param input_token_count_sum: 消耗token统计 输入token总数。
        :type input_token_count_sum: int (optional)

        :param output_token_count_sum: 输出token总数。
        :type output_token_count_sum: int (optional)

        :param score_distribution: 评分分布。数值评分按区间统计，枚举和布尔按值统计。
        :type score_distribution: List[EvalScoreDistributionItem] (optional)
        """
        super().__init__()
        self.evaluator_id = evaluator_id
        self.evaluator_name = evaluator_name
        self.method = method
        self.total_count = total_count
        self.success_count = success_count
        self.failed_count = failed_count
        self.success_rate = success_rate
        self.score_type = score_type
        self.score_range = score_range
        self.score_avg = score_avg
        self.normalized_score_avg = normalized_score_avg
        self.duration_ms_avg = duration_ms_avg
        self.input_token_count_sum = input_token_count_sum
        self.output_token_count_sum = output_token_count_sum
        self.score_distribution = score_distribution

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
        if self.method is not None:
            result['method'] = self.method
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.success_count is not None:
            result['successCount'] = self.success_count
        if self.failed_count is not None:
            result['failedCount'] = self.failed_count
        if self.success_rate is not None:
            result['successRate'] = self.success_rate
        if self.score_type is not None:
            result['scoreType'] = self.score_type
        if self.score_range is not None:
            result['scoreRange'] = self.score_range.to_dict()
        if self.score_avg is not None:
            result['scoreAvg'] = self.score_avg
        if self.normalized_score_avg is not None:
            result['normalizedScoreAvg'] = self.normalized_score_avg
        if self.duration_ms_avg is not None:
            result['durationMsAvg'] = self.duration_ms_avg
        if self.input_token_count_sum is not None:
            result['inputTokenCountSum'] = self.input_token_count_sum
        if self.output_token_count_sum is not None:
            result['outputTokenCountSum'] = self.output_token_count_sum
        if self.score_distribution is not None:
            result['scoreDistribution'] = [i.to_dict() for i in self.score_distribution]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalEvaluatorStatistics

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('evaluatorId') is not None:
            self.evaluator_id = m.get('evaluatorId')
        if m.get('evaluatorName') is not None:
            self.evaluator_name = m.get('evaluatorName')
        if m.get('method') is not None:
            self.method = m.get('method')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('successCount') is not None:
            self.success_count = m.get('successCount')
        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')
        if m.get('successRate') is not None:
            self.success_rate = m.get('successRate')
        if m.get('scoreType') is not None:
            self.score_type = m.get('scoreType')
        if m.get('scoreRange') is not None:
            self.score_range = EvalScoreRange().from_dict(m.get('scoreRange'))
        if m.get('scoreAvg') is not None:
            self.score_avg = m.get('scoreAvg')
        if m.get('normalizedScoreAvg') is not None:
            self.normalized_score_avg = m.get('normalizedScoreAvg')
        if m.get('durationMsAvg') is not None:
            self.duration_ms_avg = m.get('durationMsAvg')
        if m.get('inputTokenCountSum') is not None:
            self.input_token_count_sum = m.get('inputTokenCountSum')
        if m.get('outputTokenCountSum') is not None:
            self.output_token_count_sum = m.get('outputTokenCountSum')
        if m.get('scoreDistribution') is not None:
            self.score_distribution = [EvalScoreDistributionItem().from_dict(i) for i in m.get('scoreDistribution')]
        return self
