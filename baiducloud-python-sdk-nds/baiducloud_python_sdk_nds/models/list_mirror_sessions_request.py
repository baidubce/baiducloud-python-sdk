"""
Request entity for ListMirrorSessionsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListMirrorSessionsRequest(AbstractModel):
    """
    Request entity for ListMirrorSessionsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, source_type=None, marker=None, max_keys=None):
        """
        Initialize ListMirrorSessionsRequest request entity.

        :param source_type: source_type parameter
        :type source_type: str (optional)

        :param marker: marker parameter
        :type marker: str (optional)

        :param max_keys: max_keys parameter
        :type max_keys: int (optional)
        """
        super().__init__()
        self.source_type = source_type
        self.marker = marker
        self.max_keys = max_keys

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
        :rtype: ListMirrorSessionsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('maxKeys') is not None:
            self.max_keys = m.get('maxKeys')
        return self
