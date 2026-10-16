"""
Request entity for ListVersionsByFunctionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListVersionsByFunctionRequest(AbstractModel):
    """
    Request entity for ListVersionsByFunctionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, marker=None, max_items=None):
        """
        Initialize ListVersionsByFunctionRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param marker: marker parameter
        :type marker: int (optional)

        :param max_items: max_items parameter
        :type max_items: int (optional)
        """
        super(ListVersionsByFunctionRequest, self).__init__()
        self.function_name = function_name
        self.marker = marker
        self.max_items = max_items

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(ListVersionsByFunctionRequest, self).to_dict()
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
        :rtype: ListVersionsByFunctionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('Marker') is not None:
            self.marker = m.get('Marker')
        if m.get('MaxItems') is not None:
            self.max_items = m.get('MaxItems')
        return self
