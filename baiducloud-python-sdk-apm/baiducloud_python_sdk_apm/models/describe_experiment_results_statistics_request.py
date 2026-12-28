"""
Request entity for DescribeExperimentResultsStatisticsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeExperimentResultsStatisticsRequest(AbstractModel):
    """
    Request entity for DescribeExperimentResultsStatisticsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, experiment_run_id, evaluator_id=None):
        """
        Initialize DescribeExperimentResultsStatisticsRequest request entity.

        :param experiment_run_id: 实验记录ID。
        :type experiment_run_id: str (required)

        :param evaluator_id: 评估器ID，若未设置，表示归一化分数。
        :type evaluator_id: str (optional)
        """
        super().__init__()
        self.experiment_run_id = experiment_run_id
        self.evaluator_id = evaluator_id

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
        if self.experiment_run_id is not None:
            result['experimentRunId'] = self.experiment_run_id
        if self.evaluator_id is not None:
            result['evaluatorId'] = self.evaluator_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeExperimentResultsStatisticsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('experimentRunId') is not None:
            self.experiment_run_id = m.get('experimentRunId')
        if m.get('evaluatorId') is not None:
            self.evaluator_id = m.get('evaluatorId')
        return self
