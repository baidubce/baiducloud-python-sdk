"""
Request entity for SetReservedConcurrencyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SetReservedConcurrencyRequest(AbstractModel):
    """
    Request entity for SetReservedConcurrencyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, reserved_concurrent_executions):
        """
        Initialize SetReservedConcurrencyRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param reserved_concurrent_executions: reserved_concurrent_executions parameter
        :type reserved_concurrent_executions: int (required)
        """
        super(SetReservedConcurrencyRequest, self).__init__()
        self.function_name = function_name
        self.reserved_concurrent_executions = reserved_concurrent_executions

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(SetReservedConcurrencyRequest, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.reserved_concurrent_executions is not None:
            result['ReservedConcurrentExecutions'] = self.reserved_concurrent_executions
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SetReservedConcurrencyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('ReservedConcurrentExecutions') is not None:
            self.reserved_concurrent_executions = m.get('ReservedConcurrentExecutions')
        return self
