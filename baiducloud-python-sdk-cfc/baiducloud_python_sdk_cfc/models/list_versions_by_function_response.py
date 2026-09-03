"""
Request entity for ListVersionsByFunctionResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.function_configuration import FunctionConfiguration


class ListVersionsByFunctionResponse(BceResponse):
    """
    ListVersionsByFunctionResponse
    """

    def __init__(self, versions=None):
        """
        Initialize ListVersionsByFunctionResponse response.

        :param versions: versions field
        :type versions: FunctionConfiguration (optional)
        """
        super().__init__()
        self.versions = versions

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
        if self.versions is not None:
            result['Versions'] = self.versions.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListVersionsByFunctionResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Versions') is not None:
            self.versions = FunctionConfiguration().from_dict(m.get('Versions'))
        return self
