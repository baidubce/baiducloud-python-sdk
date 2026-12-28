"""
Request entity for UpdateTrajectoryPipelineStateRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateTrajectoryPipelineStateRequest(AbstractModel):
    """
    Request entity for UpdateTrajectoryPipelineStateRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, state):
        """
        Initialize UpdateTrajectoryPipelineStateRequest request entity.

        :param state: trajectory采集任务状态，可选项为 RUNNING - 启动 PAUSED - 暂停。
        :type state: str (required)
        """
        super().__init__()
        self.state = state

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
        if self.state is not None:
            result['state'] = self.state
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateTrajectoryPipelineStateRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('state') is not None:
            self.state = m.get('state')
        return self
