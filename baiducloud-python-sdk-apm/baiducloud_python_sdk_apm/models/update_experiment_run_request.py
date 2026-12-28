"""
Request entity for UpdateExperimentRunRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.experiment_run_statistics_request import ExperimentRunStatisticsRequest


class UpdateExperimentRunRequest(AbstractModel):
    """
    Request entity for UpdateExperimentRunRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, state=None, reason=None, statistics=None):
        """
        Initialize UpdateExperimentRunRequest request entity.

        :param id: 实验记录 ID。
        :type id: str (required)

        :param state: state parameter
        :type state: str (optional)

        :param reason: 处于该状态的原因。
        :type reason: str (optional)

        :param statistics: statistics parameter
        :type statistics: ExperimentRunStatisticsRequest (optional)
        """
        super().__init__()
        self.id = id
        self.state = state
        self.reason = reason
        self.statistics = statistics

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
        if self.state is not None:
            result['state'] = self.state
        if self.reason is not None:
            result['reason'] = self.reason
        if self.statistics is not None:
            result['statistics'] = self.statistics.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateExperimentRunRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        if m.get('statistics') is not None:
            self.statistics = ExperimentRunStatisticsRequest().from_dict(m.get('statistics'))
        return self
