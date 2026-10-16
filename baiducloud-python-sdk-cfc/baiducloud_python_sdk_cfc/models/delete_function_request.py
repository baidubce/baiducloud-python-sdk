"""
Request entity for DeleteFunctionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DeleteFunctionRequest(AbstractModel):
    """
    Request entity for DeleteFunctionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, qualifier=None):
        """
        Initialize DeleteFunctionRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param qualifier: qualifier parameter
        :type qualifier: str (optional)
        """
        super(DeleteFunctionRequest, self).__init__()
        self.function_name = function_name
        self.qualifier = qualifier

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(DeleteFunctionRequest, self).to_dict()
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
        :rtype: DeleteFunctionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('Qualifier') is not None:
            self.qualifier = m.get('Qualifier')
        return self
