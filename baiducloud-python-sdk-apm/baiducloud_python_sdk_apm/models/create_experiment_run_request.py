"""
Request entity for CreateExperimentRunRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.experiment_target import ExperimentTarget


class CreateExperimentRunRequest(AbstractModel):
    """
    Request entity for CreateExperimentRunRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, experiment_strategy_id, name, execute_type, target=None):
        """
        Initialize CreateExperimentRunRequest request entity.

        :param experiment_strategy_id: 实验策略ID。
        :type experiment_strategy_id: str (required)

        :param name: 实验记录名称。
        :type name: str (required)

        :param execute_type: 执行方式，可选项为 PLATFORM - 平台执行 LOCAL - 本地执行。
        :type execute_type: str (required)

        :param target: target parameter
        :type target: ExperimentTarget (optional)
        """
        super().__init__()
        self.experiment_strategy_id = experiment_strategy_id
        self.name = name
        self.execute_type = execute_type
        self.target = target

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
        if self.experiment_strategy_id is not None:
            result['experimentStrategyId'] = self.experiment_strategy_id
        if self.name is not None:
            result['name'] = self.name
        if self.execute_type is not None:
            result['executeType'] = self.execute_type
        if self.target is not None:
            result['target'] = self.target.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateExperimentRunRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('experimentStrategyId') is not None:
            self.experiment_strategy_id = m.get('experimentStrategyId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('executeType') is not None:
            self.execute_type = m.get('executeType')
        if m.get('target') is not None:
            self.target = ExperimentTarget().from_dict(m.get('target'))
        return self
