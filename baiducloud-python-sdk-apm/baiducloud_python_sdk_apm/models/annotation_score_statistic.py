"""
AnnotationScoreStatistic information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.annotation_score_bucket import AnnotationScoreBucket

from baiducloud_python_sdk_apm.models.annotation_score_range import AnnotationScoreRange


class AnnotationScoreStatistic(AbstractModel):
    """
    AnnotationScoreStatistic
    """

    def __init__(
        self,
        score_config_id=None,
        score_config_name=None,
        score_type=None,
        multi_select=None,
        total_count=None,
        score_distribution=None,
        score_range=None,
        score_avg=None,
        normalized_score_avg=None,
    ):
        """
        Initialize AnnotationScoreStatistic instance.

        :param score_config_id: 评分项配置 ID。
        :type score_config_id: str (optional)

        :param score_config_name: 评分项名称。
        :type score_config_name: str (optional)

        :param score_type: 评分类型。
        :type score_type: str (optional)

        :param multi_select: 仅 ENUM 返回，true 为多选，false 为单选。
        :type multi_select: bool (optional)

        :param total_count: 已填写该项的 Trace 数。
        :type total_count: int (optional)

        :param score_distribution: score_distribution attribute
        :type score_distribution: List[AnnotationScoreBucket] (optional)

        :param score_range: score_range attribute
        :type score_range: AnnotationScoreRange (optional)

        :param score_avg: 两个均分仅在该项有有效数值评分时返回，0 分参与计算 该项原始分之和 / 该项有效评分条数。
        :type score_avg: float (optional)

        :param normalized_score_avg: normalized_score_avg attribute
        :type normalized_score_avg: float (optional)
        """
        super().__init__()
        self.score_config_id = score_config_id
        self.score_config_name = score_config_name
        self.score_type = score_type
        self.multi_select = multi_select
        self.total_count = total_count
        self.score_distribution = score_distribution
        self.score_range = score_range
        self.score_avg = score_avg
        self.normalized_score_avg = normalized_score_avg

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
        if self.score_config_id is not None:
            result['scoreConfigId'] = self.score_config_id
        if self.score_config_name is not None:
            result['scoreConfigName'] = self.score_config_name
        if self.score_type is not None:
            result['scoreType'] = self.score_type
        if self.multi_select is not None:
            result['multiSelect'] = self.multi_select
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.score_distribution is not None:
            result['scoreDistribution'] = [i.to_dict() for i in self.score_distribution]
        if self.score_range is not None:
            result['scoreRange'] = self.score_range.to_dict()
        if self.score_avg is not None:
            result['scoreAvg'] = self.score_avg
        if self.normalized_score_avg is not None:
            result['normalizedScoreAvg'] = self.normalized_score_avg
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AnnotationScoreStatistic

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('scoreConfigId') is not None:
            self.score_config_id = m.get('scoreConfigId')
        if m.get('scoreConfigName') is not None:
            self.score_config_name = m.get('scoreConfigName')
        if m.get('scoreType') is not None:
            self.score_type = m.get('scoreType')
        if m.get('multiSelect') is not None:
            self.multi_select = m.get('multiSelect')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('scoreDistribution') is not None:
            self.score_distribution = [AnnotationScoreBucket().from_dict(i) for i in m.get('scoreDistribution')]
        if m.get('scoreRange') is not None:
            self.score_range = AnnotationScoreRange().from_dict(m.get('scoreRange'))
        if m.get('scoreAvg') is not None:
            self.score_avg = m.get('scoreAvg')
        if m.get('normalizedScoreAvg') is not None:
            self.normalized_score_avg = m.get('normalizedScoreAvg')
        return self
