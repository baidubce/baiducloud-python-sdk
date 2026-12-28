"""
AnnotationScoreFilter information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AnnotationScoreFilter(AbstractModel):
    """
    AnnotationScoreFilter
    """

    def __init__(self, score_config_id=None, min_score=None, max_score=None, score_values=None):
        """
        Initialize AnnotationScoreFilter instance.

        :param score_config_id: 评分项配置 ID。
        :type score_config_id: str (optional)

        :param min_score: 选填，数值项原始分值下限，含此值。上下限至少传一项。
        :type min_score: float (optional)

        :param max_score: 选填，原始分值上限，含此值，不小于下限。
        :type max_score: float (optional)

        :param score_values: score_values attribute
        :type score_values: List[str] (optional)
        """
        super().__init__()
        self.score_config_id = score_config_id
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
        if self.score_config_id is not None:
            result['scoreConfigId'] = self.score_config_id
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
        :rtype: AnnotationScoreFilter

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('scoreConfigId') is not None:
            self.score_config_id = m.get('scoreConfigId')
        if m.get('minScore') is not None:
            self.min_score = m.get('minScore')
        if m.get('maxScore') is not None:
            self.max_score = m.get('maxScore')
        if m.get('scoreValues') is not None:
            self.score_values = m.get('scoreValues')
        return self
