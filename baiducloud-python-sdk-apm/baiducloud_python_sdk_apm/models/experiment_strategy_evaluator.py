"""
ExperimentStrategyEvaluator information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.experiment_strategy_parameter import ExperimentStrategyParameter


class ExperimentStrategyEvaluator(AbstractModel):
    """
    ExperimentStrategyEvaluator
    """

    def __init__(self, id=None, name=None, parameters=None):
        """
        Initialize ExperimentStrategyEvaluator instance.

        :param id: 评估器 ID。
        :type id: str (optional)

        :param name: 评估器名称。能够查询到所绑定的评估器名称时返回。
        :type name: str (optional)

        :param parameters: 评估器参数。
        :type parameters: List[ExperimentStrategyParameter] (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.parameters = parameters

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
        if self.name is not None:
            result['name'] = self.name
        if self.parameters is not None:
            result['parameters'] = [i.to_dict() for i in self.parameters]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentStrategyEvaluator

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('parameters') is not None:
            self.parameters = [ExperimentStrategyParameter().from_dict(i) for i in m.get('parameters')]
        return self
