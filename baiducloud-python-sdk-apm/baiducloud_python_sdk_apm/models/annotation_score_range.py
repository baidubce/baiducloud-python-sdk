"""
AnnotationScoreRange information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AnnotationScoreRange(AbstractModel):
    """
    AnnotationScoreRange
    """

    def __init__(self, min=None, max=None):
        """
        Initialize AnnotationScoreRange instance.

        :param min: 数值评分下限，仅 number 类型适用。
        :type min: float (optional)

        :param max: 数值评分上限，仅 number 类型适用。
        :type max: float (optional)
        """
        super().__init__()
        self.min = min
        self.max = max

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
        if self.min is not None:
            result['min'] = self.min
        if self.max is not None:
            result['max'] = self.max
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AnnotationScoreRange

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('min') is not None:
            self.min = m.get('min')
        if m.get('max') is not None:
            self.max = m.get('max')
        return self
