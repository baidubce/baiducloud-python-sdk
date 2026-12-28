"""
Request entity for CreateEvaluationRunRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.eval_run_strategy import EvalRunStrategy


class CreateEvaluationRunRequest(AbstractModel):
    """
    Request entity for CreateEvaluationRunRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, evaluation_strategy_id, run_strategy, llm_api_id=None):
        """
        Initialize CreateEvaluationRunRequest request entity.

        :param name: 任务名称，最多128个字符，不能包含控制字符，首尾不能有空格，同一APM实例下唯一。
        :type name: str (required)

        :param evaluation_strategy_id: 当前用户默认APM实例下的策略。
        :type evaluation_strategy_id: str (required)

        :param llm_api_id: 绑定评估器中存在LLM_AS_A_JUDGE时必填。引用可访问的LLM API。
        :type llm_api_id: str (optional)

        :param run_strategy: run_strategy parameter
        :type run_strategy: EvalRunStrategy (required)
        """
        super().__init__()
        self.name = name
        self.evaluation_strategy_id = evaluation_strategy_id
        self.llm_api_id = llm_api_id
        self.run_strategy = run_strategy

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
        if self.evaluation_strategy_id is not None:
            result['evaluationStrategyId'] = self.evaluation_strategy_id
        if self.llm_api_id is not None:
            result['llmApiId'] = self.llm_api_id
        if self.run_strategy is not None:
            result['runStrategy'] = self.run_strategy.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateEvaluationRunRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('evaluationStrategyId') is not None:
            self.evaluation_strategy_id = m.get('evaluationStrategyId')
        if m.get('llmApiId') is not None:
            self.llm_api_id = m.get('llmApiId')
        if m.get('runStrategy') is not None:
            self.run_strategy = EvalRunStrategy().from_dict(m.get('runStrategy'))
        return self
