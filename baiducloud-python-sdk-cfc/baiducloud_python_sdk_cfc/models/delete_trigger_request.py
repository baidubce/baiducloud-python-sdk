"""
Request entity for DeleteTriggerRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DeleteTriggerRequest(AbstractModel):
    """
    Request entity for DeleteTriggerRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, target, source, relation_id):
        """
        Initialize DeleteTriggerRequest request entity.

        :param target: target parameter
        :type target: str (required)

        :param source: source parameter
        :type source: str (required)

        :param relation_id: relation_id parameter
        :type relation_id: str (required)
        """
        super(DeleteTriggerRequest, self).__init__()
        self.target = target
        self.source = source
        self.relation_id = relation_id

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super(DeleteTriggerRequest, self).to_dict()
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
        :rtype: DeleteTriggerRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Target') is not None:
            self.target = m.get('Target')
        if m.get('Source') is not None:
            self.source = m.get('Source')
        if m.get('RelationId') is not None:
            self.relation_id = m.get('RelationId')
        return self
