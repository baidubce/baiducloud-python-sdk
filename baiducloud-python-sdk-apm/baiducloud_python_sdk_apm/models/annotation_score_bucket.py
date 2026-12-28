"""
AnnotationScoreBucket information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AnnotationScoreBucket(AbstractModel):
    """
    AnnotationScoreBucket
    """

    def __init__(self, lower_bound=None, upper_bound=None, count=None):
        """
        Initialize AnnotationScoreBucket instance.

        :param lower_bound: 分数区间下界。
        :type lower_bound: float (optional)

        :param upper_bound: 分数区间上界。
        :type upper_bound: float (optional)

        :param count: 匹配的样本数。
        :type count: int (optional)
        """
        super().__init__()
        self.lower_bound = lower_bound
        self.upper_bound = upper_bound
        self.count = count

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
        if self.lower_bound is not None:
            result['lowerBound'] = self.lower_bound
        if self.upper_bound is not None:
            result['upperBound'] = self.upper_bound
        if self.count is not None:
            result['count'] = self.count
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AnnotationScoreBucket

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('lowerBound') is not None:
            self.lower_bound = m.get('lowerBound')
        if m.get('upperBound') is not None:
            self.upper_bound = m.get('upperBound')
        if m.get('count') is not None:
            self.count = m.get('count')
        return self
