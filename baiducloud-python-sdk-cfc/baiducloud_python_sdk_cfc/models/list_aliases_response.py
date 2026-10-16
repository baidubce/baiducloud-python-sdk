"""
Request entity for ListAliasesResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.alias_configuration import AliasConfiguration


class ListAliasesResponse(BceResponse):
    """
    ListAliasesResponse
    """

    def __init__(self, aliases=None, next_marker=None):
        """
        Initialize ListAliasesResponse response.

        :param aliases: Alias configurations
        :type aliases: List[AliasConfiguration] (optional)

        :param next_marker: Marker for the next page
        :type next_marker: str (optional)
        """
        super(ListAliasesResponse, self).__init__()
        self.aliases = aliases
        self.next_marker = next_marker

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super(ListAliasesResponse, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.aliases is not None:
            result['Aliases'] = [i.to_dict() for i in self.aliases]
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
        :rtype: ListAliasesResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Aliases') is not None:
            self.aliases = [AliasConfiguration().from_dict(i) for i in m.get('Aliases')]
        if m.get('NextMarker') is not None:
            self.next_marker = m.get('NextMarker')
        return self
