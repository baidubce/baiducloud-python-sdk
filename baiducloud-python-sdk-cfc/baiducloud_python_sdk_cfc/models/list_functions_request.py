"""
Request entity for ListFunctionsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListFunctionsRequest(AbstractModel):
    """
    Request entity for ListFunctionsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        function_version=None,
        marker=None,
        max_items=None,
        page=None,
        page_size=None,
        search_fn=None,
        runtime=None,
        service_name=None,
    ):
        """
        Initialize ListFunctionsRequest request entity.

        :param function_version: function_version parameter
        :type function_version: str (optional)

        :param marker: marker parameter
        :type marker: str (optional)

        :param max_items: max_items parameter
        :type max_items: int (optional)

        :param page: page parameter
        :type page: int (optional)

        :param page_size: page_size parameter
        :type page_size: int (optional)

        :param search_fn: search_fn parameter
        :type search_fn: str (optional)

        :param runtime: runtime parameter
        :type runtime: str (optional)

        :param service_name: service_name parameter
        :type service_name: str (optional)
        """
        super().__init__()
        self.function_version = function_version
        self.marker = marker
        self.max_items = max_items
        self.page = page
        self.page_size = page_size
        self.search_fn = search_fn
        self.runtime = runtime
        self.service_name = service_name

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
        :rtype: ListFunctionsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionVersion') is not None:
            self.function_version = m.get('FunctionVersion')
        if m.get('Marker') is not None:
            self.marker = m.get('Marker')
        if m.get('MaxItems') is not None:
            self.max_items = m.get('MaxItems')
        if m.get('page') is not None:
            self.page = m.get('page')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('searchFN') is not None:
            self.search_fn = m.get('searchFN')
        if m.get('runtime') is not None:
            self.runtime = m.get('runtime')
        if m.get('serviceName') is not None:
            self.service_name = m.get('serviceName')
        return self
