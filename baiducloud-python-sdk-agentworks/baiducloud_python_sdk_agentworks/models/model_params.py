"""
ModelParams information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ModelParams(AbstractModel):
    """
    ModelParams
    """

    def __init__(self, temperature=None, top_p=None):
        """
        Initialize ModelParams instance.

        :param temperature: 采样温度。
        :type temperature: float (optional)

        :param top_p: 核采样 topP。
        :type top_p: float (optional)
        """
        super().__init__()
        self.temperature = temperature
        self.top_p = top_p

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
        if self.temperature is not None:
            result['temperature'] = self.temperature
        if self.top_p is not None:
            result['topP'] = self.top_p
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ModelParams

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('temperature') is not None:
            self.temperature = m.get('temperature')
        if m.get('topP') is not None:
            self.top_p = m.get('topP')
        return self
