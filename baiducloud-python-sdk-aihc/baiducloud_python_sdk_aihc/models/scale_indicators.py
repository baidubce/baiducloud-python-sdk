"""
ScaleIndicators information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ScaleIndicators(AbstractModel):
    """
    ScaleIndicators
    """

    def __init__(self, default_indicators=None, custom_indicators=None):
        """
        Initialize ScaleIndicators instance.

        :param default_indicators: default_indicators attribute
        :type default_indicators: Dict[str, int] (optional)

        :param custom_indicators: custom_indicators attribute
        :type custom_indicators: Dict[str, float] (optional)
        """
        super().__init__()
        self.default_indicators = default_indicators
        self.custom_indicators = custom_indicators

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
        if self.default_indicators is not None:
            result['defaultIndicators'] = self.default_indicators
        if self.custom_indicators is not None:
            result['customIndicators'] = self.custom_indicators
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ScaleIndicators

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('defaultIndicators') is not None:
            self.default_indicators = m.get('defaultIndicators')
        if m.get('customIndicators') is not None:
            self.custom_indicators = m.get('customIndicators')
        return self
