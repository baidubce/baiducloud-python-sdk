"""
Request entity for UpdateExperimentStrategyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.experiment_strategy_evaluation_request import ExperimentStrategyEvaluationRequest


class UpdateExperimentStrategyRequest(AbstractModel):
    """
    Request entity for UpdateExperimentStrategyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, name, dataset_id, description=None, evaluation=None):
        """
        Initialize UpdateExperimentStrategyRequest request entity.

        :param id: 实验策略 ID。
        :type id: str (required)

        :param name: 计划名称。
        :type name: str (required)

        :param description: 描述。
        :type description: str (optional)

        :param dataset_id: 输入数据集ID。
        :type dataset_id: str (required)

        :param evaluation: evaluation parameter
        :type evaluation: ExperimentStrategyEvaluationRequest (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.description = description
        self.dataset_id = dataset_id
        self.evaluation = evaluation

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
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id
        if self.evaluation is not None:
            result['evaluation'] = self.evaluation.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateExperimentStrategyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')
        if m.get('evaluation') is not None:
            self.evaluation = ExperimentStrategyEvaluationRequest().from_dict(m.get('evaluation'))
        return self
