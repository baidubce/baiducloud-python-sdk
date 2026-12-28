"""
ExperimentRunStrategy information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.experiment_run_evaluation import ExperimentRunEvaluation


class ExperimentRunStrategy(AbstractModel):
    """
    ExperimentRunStrategy
    """

    def __init__(self, id=None, name=None, dataset_id=None, evaluation=None):
        """
        Initialize ExperimentRunStrategy instance.

        :param id: 实验策略 ID。
        :type id: str (optional)

        :param name: 实验策略名称。
        :type name: str (optional)

        :param dataset_id: 输入数据集ID。
        :type dataset_id: str (optional)

        :param evaluation: evaluation attribute
        :type evaluation: ExperimentRunEvaluation (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.dataset_id = dataset_id
        self.evaluation = evaluation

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
        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id
        if self.evaluation is not None:
            result['evaluation'] = self.evaluation.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentRunStrategy

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')
        if m.get('evaluation') is not None:
            self.evaluation = ExperimentRunEvaluation().from_dict(m.get('evaluation'))
        return self
