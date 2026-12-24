"""
Response model for SetReservedConcurrencyResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class SetReservedConcurrencyResponse(BceResponse):
    """
    SetReservedConcurrencyResponse
    """

    def __init__(self, reserved_concurrent_executions=None):
        """
        Initialize SetReservedConcurrencyResponse response.

        :param reserved_concurrent_executions: 已设置的预留并发度。
        :type reserved_concurrent_executions: int (optional)
        """
        super().__init__()
        self.reserved_concurrent_executions = reserved_concurrent_executions

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.reserved_concurrent_executions is not None:
            result['ReservedConcurrentExecutions'] = self.reserved_concurrent_executions
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SetReservedConcurrencyResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('ReservedConcurrentExecutions') is not None:
            self.reserved_concurrent_executions = m.get('ReservedConcurrentExecutions')
        return self
