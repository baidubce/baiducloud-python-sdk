"""
Request entity for ListAliasesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListAliasesRequest(AbstractModel):
    """
    Request entity for ListAliasesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, function_name, function_version=None, marker=None, max_items=None):
        """
        Initialize ListAliasesRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param function_version: function_version parameter
        :type function_version: str (optional)

        :param marker: marker parameter
        :type marker: int (optional)

        :param max_items: max_items parameter
        :type max_items: int (optional)
        """
        super(ListAliasesRequest, self).__init__()
        self.function_name = function_name
        self.function_version = function_version
        self.marker = marker
        self.max_items = max_items

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(ListAliasesRequest, self).to_dict()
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
        :rtype: ListAliasesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('FunctionVersion') is not None:
            self.function_version = m.get('FunctionVersion')
        if m.get('Marker') is not None:
            self.marker = m.get('Marker')
        if m.get('MaxItems') is not None:
            self.max_items = m.get('MaxItems')
        return self
