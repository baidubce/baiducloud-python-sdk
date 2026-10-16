"""
Request entity for ListTriggersRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListTriggersRequest(AbstractModel):
    """
    Request entity for ListTriggersRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_brn):
        """
        Initialize ListTriggersRequest request entity.

        :param function_brn: function_brn parameter
        :type function_brn: str (required)
        """
        super(ListTriggersRequest, self).__init__()
        self.function_brn = function_brn

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(ListTriggersRequest, self).to_dict()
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
        :rtype: ListTriggersRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionBrn') is not None:
            self.function_brn = m.get('FunctionBrn')
        return self
