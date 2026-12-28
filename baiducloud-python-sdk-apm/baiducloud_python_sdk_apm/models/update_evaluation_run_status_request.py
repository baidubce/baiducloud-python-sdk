"""
Request entity for UpdateEvaluationRunStatusRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateEvaluationRunStatusRequest(AbstractModel):
    """
    Request entity for UpdateEvaluationRunStatusRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, state):
        """
        Initialize UpdateEvaluationRunStatusRequest request entity.

        :param id: 评估任务 ID。
        :type id: str (required)

        :param state: 目标状态，可选项为 TERMINATED - 终止。
        :type state: str (required)
        """
        super().__init__()
        self.id = id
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
        if self.id is not None:
            result['id'] = self.id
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
        :rtype: UpdateEvaluationRunStatusRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('state') is not None:
            self.state = m.get('state')
        return self
