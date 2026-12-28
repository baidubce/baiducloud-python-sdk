"""
ExperimentComparison information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.experiment_dataset_record import ExperimentDatasetRecord

from baiducloud_python_sdk_apm.models.compared_experiment_run import ComparedExperimentRun


class ExperimentComparison(AbstractModel):
    """
    ExperimentComparison
    """

    def __init__(self, dataset_record=None, experiment_results=None):
        """
        Initialize ExperimentComparison instance.

        :param dataset_record: dataset_record attribute
        :type dataset_record: ExperimentDatasetRecord (optional)

        :param experiment_results: 实验记录结果。
        :type experiment_results: List[ComparedExperimentRun] (optional)
        """
        super().__init__()
        self.dataset_record = dataset_record
        self.experiment_results = experiment_results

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
        if self.dataset_record is not None:
            result['datasetRecord'] = self.dataset_record.to_dict()
        if self.experiment_results is not None:
            result['experimentResults'] = [i.to_dict() for i in self.experiment_results]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentComparison

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('datasetRecord') is not None:
            self.dataset_record = ExperimentDatasetRecord().from_dict(m.get('datasetRecord'))
        if m.get('experimentResults') is not None:
            self.experiment_results = [ComparedExperimentRun().from_dict(i) for i in m.get('experimentResults')]
        return self
