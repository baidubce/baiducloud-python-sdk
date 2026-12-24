"""
PublicModelConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PublicModelConf(AbstractModel):
    """
    PublicModelConf
    """

    def __init__(self, enable=None, model_id=None, engine=None, scenario=None):
        """
        Initialize PublicModelConf instance.

        :param enable: 选填。是否关联公共模型
        :type enable: bool (optional)

        :param model_id: 选填。公共模型ID
        :type model_id: str (optional)

        :param engine: 选填。推理引擎
        :type engine: str (optional)

        :param scenario: 选填。使用场景
        :type scenario: str (optional)
        """
        super().__init__()
        self.enable = enable
        self.model_id = model_id
        self.engine = engine
        self.scenario = scenario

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
        if self.enable is not None:
            result['enable'] = self.enable
        if self.model_id is not None:
            result['modelId'] = self.model_id
        if self.engine is not None:
            result['engine'] = self.engine
        if self.scenario is not None:
            result['scenario'] = self.scenario
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PublicModelConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')
        if m.get('modelId') is not None:
            self.model_id = m.get('modelId')
        if m.get('engine') is not None:
            self.engine = m.get('engine')
        if m.get('scenario') is not None:
            self.scenario = m.get('scenario')
        return self
