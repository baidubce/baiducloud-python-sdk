"""
Model information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_agentworks.models.model_params import ModelParams


class Model(AbstractModel):
    """
    Model
    """

    def __init__(self, model_id=None, params=None):
        """
        Initialize Model instance.

        :param model_id: model_id attribute
        :type model_id: str (optional)

        :param params: params attribute
        :type params: ModelParams (optional)
        """
        super().__init__()
        self.model_id = model_id
        self.params = params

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
        if self.model_id is not None:
            result['modelId'] = self.model_id
        if self.params is not None:
            result['params'] = self.params.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Model

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('modelId') is not None:
            self.model_id = m.get('modelId')
        if m.get('params') is not None:
            self.params = ModelParams().from_dict(m.get('params'))
        return self
