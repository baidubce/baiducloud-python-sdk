"""
ExperimentStrategyEvaluationRequest information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.evaluator_reference import EvaluatorReference


class ExperimentStrategyEvaluationRequest(AbstractModel):
    """
    ExperimentStrategyEvaluationRequest
    """

    def __init__(self, evaluators=None, llm_api_id=None):
        """
        Initialize ExperimentStrategyEvaluationRequest instance.

        :param evaluators: 绑定评估器，选填。
        :type evaluators: List[EvaluatorReference] (optional)

        :param llm_api_id: 判定模型ID，绑定的评估器中存在 method=LLM_AS_A_JUDGE 时必填。
        :type llm_api_id: str (optional)
        """
        super().__init__()
        self.evaluators = evaluators
        self.llm_api_id = llm_api_id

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
        if self.evaluators is not None:
            result['evaluators'] = [i.to_dict() for i in self.evaluators]
        if self.llm_api_id is not None:
            result['llmApiId'] = self.llm_api_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentStrategyEvaluationRequest

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('evaluators') is not None:
            self.evaluators = [EvaluatorReference().from_dict(i) for i in m.get('evaluators')]
        if m.get('llmApiId') is not None:
            self.llm_api_id = m.get('llmApiId')
        return self
