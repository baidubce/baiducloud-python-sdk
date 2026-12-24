"""
CreateTriggerResponse information
"""

from baiducloud_python_sdk_core.bce_response import BceResponse

from baiducloud_python_sdk_cfc.models.relation import Relation


class CreateTriggerResponse(BceResponse):
    """
    CreateTriggerResponse
    """

    def __init__(self, relation=None):
        """
        Initialize CreateTriggerResponse instance.

        :param relation: relation attribute
        :type relation: Relation (optional)
        """
        super().__init__()
        self.relation = relation

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        Includes metadata from the parent BceResponse class.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.relation is not None:
            result['Relation'] = self.relation.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateTriggerResponse

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Relation') is not None:
            self.relation = Relation().from_dict(m.get('Relation'))
        return self
