"""
EvalOverviewStatistics information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalOverviewStatistics(AbstractModel):
    """
    EvalOverviewStatistics
    """

    def __init__(
        self,
        total_count=None,
        success_count=None,
        failed_count=None,
        success_rate=None,
        normalized_score_avg=None,
        duration_ms_avg=None,
    ):
        """
        Initialize EvalOverviewStatistics instance.

        :param total_count: 评估次数 = 成功次数 + 失败次数。
        :type total_count: int (optional)

        :param success_count: 评估成功次数。
        :type success_count: int (optional)

        :param failed_count: 评估失败次数。
        :type failed_count: int (optional)

        :param success_rate: 评估成功率，取值[0, 1]，评估次数为0时返回0。
        :type success_rate: float (optional)

        :param normalized_score_avg: 成功的 NUMBER 评分的归一化平均值，取值为 0 到 1。没有可计分的样本时可省略。
        :type normalized_score_avg: float (optional)

        :param duration_ms_avg: duration_ms_avg attribute
        :type duration_ms_avg: float (optional)
        """
        super().__init__()
        self.total_count = total_count
        self.success_count = success_count
        self.failed_count = failed_count
        self.success_rate = success_rate
        self.normalized_score_avg = normalized_score_avg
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
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.success_count is not None:
            result['successCount'] = self.success_count
        if self.failed_count is not None:
            result['failedCount'] = self.failed_count
        if self.success_rate is not None:
            result['successRate'] = self.success_rate
        if self.normalized_score_avg is not None:
            result['normalizedScoreAvg'] = self.normalized_score_avg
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
        :rtype: EvalOverviewStatistics

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('successCount') is not None:
            self.success_count = m.get('successCount')
        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')
        if m.get('successRate') is not None:
            self.success_rate = m.get('successRate')
        if m.get('normalizedScoreAvg') is not None:
            self.normalized_score_avg = m.get('normalizedScoreAvg')
        if m.get('durationMsAvg') is not None:
            self.duration_ms_avg = m.get('durationMsAvg')
        return self
