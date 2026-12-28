"""
EvalRunEvaluatorSummary information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalRunEvaluatorSummary(AbstractModel):
    """
    EvalRunEvaluatorSummary
    """

    def __init__(
        self,
        evaluator_id=None,
        evaluator_name=None,
        score_type=None,
        total_count=None,
        success_count=None,
        failed_count=None,
        score_sum=None,
        score_avg=None,
        normalized_score_avg=None,
        token_count_sum=None,
        token_count_avg=None,
        duration_ms_sum=None,
        duration_ms_avg=None,
    ):
        """
        Initialize EvalRunEvaluatorSummary instance.

        :param evaluator_id: 评估器 ID。
        :type evaluator_id: str (optional)

        :param evaluator_name: 评估器名称。
        :type evaluator_name: str (optional)

        :param score_type: 得分类型。NUMBER 为数值，BOOLEAN 为布尔，ENUM 为枚举。
        :type score_type: str (optional)

        :param total_count: 统计数据 已评估总数 = successCount + failedCount。
        :type total_count: int (optional)

        :param success_count: 成功评估数。
        :type success_count: int (optional)

        :param failed_count: 失败评估数。
        :type failed_count: int (optional)

        :param score_sum: 原始得分之和。
        :type score_sum: float (optional)

        :param score_avg: 平均原始得分。
        :type score_avg: float (optional)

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
        """
        super().__init__()
        self.evaluator_id = evaluator_id
        self.evaluator_name = evaluator_name
        self.score_type = score_type
        self.total_count = total_count
        self.success_count = success_count
        self.failed_count = failed_count
        self.score_sum = score_sum
        self.score_avg = score_avg
        self.normalized_score_avg = normalized_score_avg
        self.token_count_sum = token_count_sum
        self.token_count_avg = token_count_avg
        self.duration_ms_sum = duration_ms_sum
        self.duration_ms_avg = duration_ms_avg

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
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.success_count is not None:
            result['successCount'] = self.success_count
        if self.failed_count is not None:
            result['failedCount'] = self.failed_count
        if self.score_sum is not None:
            result['scoreSum'] = self.score_sum
        if self.score_avg is not None:
            result['scoreAvg'] = self.score_avg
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
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalRunEvaluatorSummary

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
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('successCount') is not None:
            self.success_count = m.get('successCount')
        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')
        if m.get('scoreSum') is not None:
            self.score_sum = m.get('scoreSum')
        if m.get('scoreAvg') is not None:
            self.score_avg = m.get('scoreAvg')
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
        return self
