"""
Request entity for DeleteWorkflowRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DeleteWorkflowRequest(AbstractModel):
    """
    Request entity for DeleteWorkflowRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, flow_name):
        """
        Initialize DeleteWorkflowRequest request entity.

        :param flow_name: flow_name parameter
        :type flow_name: str (required)
        """
        super(DeleteWorkflowRequest, self).__init__()
        self.flow_name = flow_name

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(DeleteWorkflowRequest, self).to_dict()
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
        :rtype: DeleteWorkflowRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('flowName') is not None:
            self.flow_name = m.get('flowName')
        return self
