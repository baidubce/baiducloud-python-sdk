"""
ExperimentStrategyEvaluation information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.experiment_strategy_evaluator import ExperimentStrategyEvaluator


class ExperimentStrategyEvaluation(AbstractModel):
    """
    ExperimentStrategyEvaluation
    """

    def __init__(self, evaluators=None, llm_api_id=None, llm_api_name=None):
        """
        Initialize ExperimentStrategyEvaluation instance.

        :param evaluators: 评估器列表。
        :type evaluators: List[ExperimentStrategyEvaluator] (optional)

        :param llm_api_id: LLM_AS_A_JUDGE 评估器使用的模型ID。
        :type llm_api_id: str (optional)

        :param llm_api_name: LLM_AS_A_JUDGE 评估器使用的模型名称。
        :type llm_api_name: str (optional)
        """
        super().__init__()
        self.evaluators = evaluators
        self.llm_api_id = llm_api_id
        self.llm_api_name = llm_api_name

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
        if self.llm_api_name is not None:
            result['llmApiName'] = self.llm_api_name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentStrategyEvaluation

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('evaluators') is not None:
            self.evaluators = [ExperimentStrategyEvaluator().from_dict(i) for i in m.get('evaluators')]
        if m.get('llmApiId') is not None:
            self.llm_api_id = m.get('llmApiId')
        if m.get('llmApiName') is not None:
            self.llm_api_name = m.get('llmApiName')
        return self
