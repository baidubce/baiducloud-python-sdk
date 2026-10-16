"""
Request entity for ListTriggersResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.relation import Relation


class ListTriggersResponse(BceResponse):
    """
    ListTriggersResponse
    """

    def __init__(self, relation=None):
        """
        Initialize ListTriggersResponse response.

        :param relation: Trigger relations
        :type relation: List[Relation] (optional)
        """
        super(ListTriggersResponse, self).__init__()
        self.relation = relation

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super(ListTriggersResponse, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.relation is not None:
            result['Relation'] = [i.to_dict() for i in self.relation]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListTriggersResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Relation') is not None:
            self.relation = [Relation().from_dict(i) for i in m.get('Relation')]
        return self
