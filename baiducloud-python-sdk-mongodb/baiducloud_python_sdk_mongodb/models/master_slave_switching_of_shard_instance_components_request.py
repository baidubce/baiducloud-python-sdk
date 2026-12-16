"""
Request entity for MasterSlaveSwitchingOfShardInstanceComponentsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class MasterSlaveSwitchingOfShardInstanceComponentsRequest(AbstractModel):
    """
    Request entity for MasterSlaveSwitchingOfShardInstanceComponentsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, node_id):
        """
        Initialize MasterSlaveSwitchingOfShardInstanceComponentsRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param node_id: node_id parameter
        :type node_id: str (required)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.node_id = node_id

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
        :rtype: MasterSlaveSwitchingOfShardInstanceComponentsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')
        return self
