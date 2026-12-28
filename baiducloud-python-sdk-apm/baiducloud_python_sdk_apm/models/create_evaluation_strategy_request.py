"""
Request entity for CreateEvaluationStrategyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.eval_datasource import EvalDatasource
from baiducloud_python_sdk_apm.models.evaluator_reference import EvaluatorReference


class CreateEvaluationStrategyRequest(AbstractModel):
    """
    Request entity for CreateEvaluationStrategyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, datasource, evaluators, description=None):
        """
        Initialize CreateEvaluationStrategyRequest request entity.

        :param name: 策略名称，最多128个字符，不能包含控制字符，首尾不能有空格，同一APM实例下唯一。
        :type name: str (required)

        :param description: 策略描述。
        :type description: str (optional)

        :param datasource: datasource parameter
        :type datasource: EvalDatasource (required)

        :param evaluators: 绑定的评估器，1~20个，不能重复。
        :type evaluators: List[EvaluatorReference] (required)
        """
        super().__init__()
        self.name = name
        self.description = description
        self.datasource = datasource
        self.evaluators = evaluators

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.datasource is not None:
            result['datasource'] = self.datasource.to_dict()
        if self.evaluators is not None:
            result['evaluators'] = [i.to_dict() for i in self.evaluators]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateEvaluationStrategyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('datasource') is not None:
            self.datasource = EvalDatasource().from_dict(m.get('datasource'))
        if m.get('evaluators') is not None:
            self.evaluators = [EvaluatorReference().from_dict(i) for i in m.get('evaluators')]
        return self
