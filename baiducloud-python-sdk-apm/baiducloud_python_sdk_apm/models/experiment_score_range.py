"""
ExperimentScoreRange information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExperimentScoreRange(AbstractModel):
    """
    ExperimentScoreRange
    """

    def __init__(self, id=None, min_score=None, max_score=None, score_values=None):
        """
        Initialize ExperimentScoreRange instance.

        :param id: 评估器 ID。数值条件可省略，此时按综合归一化得分计算。按布尔或枚举值筛选时必填。
        :type id: str (optional)

        :param min_score: 数值评分的归一化下限，含边界。与 maxScore 同时填写，范围为 0 到 1。
        :type min_score: float (optional)

        :param max_score: 数值评分的归一化上限，含边界，不能小于 minScore。
        :type max_score: float (optional)

        :param score_values: score_values attribute
        :type score_values: List[str] (optional)
        """
        super().__init__()
        self.id = id
        self.min_score = min_score
        self.max_score = max_score
        self.score_values = score_values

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
        if self.min_score is not None:
            result['minScore'] = self.min_score
        if self.max_score is not None:
            result['maxScore'] = self.max_score
        if self.score_values is not None:
            result['scoreValues'] = self.score_values
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentScoreRange

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('minScore') is not None:
            self.min_score = m.get('minScore')
        if m.get('maxScore') is not None:
            self.max_score = m.get('maxScore')
        if m.get('scoreValues') is not None:
            self.score_values = m.get('scoreValues')
        return self
