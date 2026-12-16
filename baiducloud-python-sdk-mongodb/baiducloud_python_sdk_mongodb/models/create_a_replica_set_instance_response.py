"""
Request entity for CreateAReplicaSetInstanceResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_mongodb.models.db_instance_simple_model import DbInstanceSimpleModel


class CreateAReplicaSetInstanceResponse(BceResponse):
    """
    CreateAReplicaSetInstanceResponse
    """

    def __init__(self, db_instance_simple_models=None):
        """
        Initialize CreateAReplicaSetInstanceResponse response.

        :param db_instance_simple_models: db_instance_simple_models field
        :type db_instance_simple_models: DbInstanceSimpleModel (optional)
        """
        super().__init__()
        self.db_instance_simple_models = db_instance_simple_models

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
        if self.db_instance_simple_models is not None:
            result['dbInstanceSimpleModels'] = self.db_instance_simple_models.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateAReplicaSetInstanceResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceSimpleModels') is not None:
            self.db_instance_simple_models = DbInstanceSimpleModel().from_dict(m.get('dbInstanceSimpleModels'))
        return self
