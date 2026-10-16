# -*- coding: utf-8 -*-
"""
Request entity for ListFunctionsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.function_configuration import FunctionConfiguration


class ListFunctionsResponse(BceResponse):
    """
    ListFunctionsResponse
    """

    def __init__(self, functions=None, next_marker=None):
        """
        Initialize ListFunctionsResponse response.

        :param functions: FunctionConfiguration数组
        :type functions: List[FunctionConfiguration] (optional)

        :param next_marker: Marker for the next page
        :type next_marker: str (optional)
        """
        super(ListFunctionsResponse, self).__init__()
        self.functions = functions
        self.next_marker = next_marker

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super(ListFunctionsResponse, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.functions is not None:
            result['Functions'] = [i.to_dict() for i in self.functions]
        if self.next_marker is not None:
            result['NextMarker'] = self.next_marker
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListFunctionsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Functions') is not None:
            self.functions = [FunctionConfiguration().from_dict(i) for i in m.get('Functions')]
        if m.get('NextMarker') is not None:
            self.next_marker = m.get('NextMarker')
        return self
