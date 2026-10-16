"""
Request entity for DeleteReservedConcurrencyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DeleteReservedConcurrencyRequest(AbstractModel):
    """
    Request entity for DeleteReservedConcurrencyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name):
        """
        Initialize DeleteReservedConcurrencyRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)
        """
        super(DeleteReservedConcurrencyRequest, self).__init__()
        self.function_name = function_name

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(DeleteReservedConcurrencyRequest, self).to_dict()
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
        :rtype: DeleteReservedConcurrencyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        return self
