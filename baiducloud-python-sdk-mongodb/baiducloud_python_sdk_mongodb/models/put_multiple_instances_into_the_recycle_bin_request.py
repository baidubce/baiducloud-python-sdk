"""
Request entity for PutMultipleInstancesIntoTheRecycleBinRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PutMultipleInstancesIntoTheRecycleBinRequest(AbstractModel):
    """
    Request entity for PutMultipleInstancesIntoTheRecycleBinRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_ids):
        """
        Initialize PutMultipleInstancesIntoTheRecycleBinRequest request entity.

        :param db_instance_ids: db_instance_ids parameter
        :type db_instance_ids: str (required)
        """
        super().__init__()
        self.db_instance_ids = db_instance_ids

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
        :rtype: PutMultipleInstancesIntoTheRecycleBinRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceIds') is not None:
            self.db_instance_ids = m.get('dbInstanceIds')
        return self
