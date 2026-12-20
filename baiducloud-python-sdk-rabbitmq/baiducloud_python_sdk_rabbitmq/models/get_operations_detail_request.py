"""
Request entity for GetOperationsDetailRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GetOperationsDetailRequest(AbstractModel):
    """
    Request entity for GetOperationsDetailRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, action_id, operation_id):
        """
        Initialize GetOperationsDetailRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param action_id: action_id parameter
        :type action_id: str (required)

        :param operation_id: operation_id parameter
        :type operation_id: str (required)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.action_id = action_id
        self.operation_id = operation_id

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetOperationsDetailRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')
        if m.get('actionId') is not None:
            self.action_id = m.get('actionId')
        if m.get('operationId') is not None:
            self.operation_id = m.get('operationId')
        return self
