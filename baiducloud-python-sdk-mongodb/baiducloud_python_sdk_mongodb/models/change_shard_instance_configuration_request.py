"""
Request entity for ChangeShardInstanceConfigurationRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ChangeShardInstanceConfigurationRequest(AbstractModel):
    """
    Request entity for ChangeShardInstanceConfigurationRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, db_instance_id, node_id, node_cpu_count, node_memory_capacity, client_token=None, node_storage=None
    ):
        """
        Initialize ChangeShardInstanceConfigurationRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param node_id: node_id parameter
        :type node_id: str (required)

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param node_cpu_count: node_cpu_count parameter
        :type node_cpu_count: int (required)

        :param node_memory_capacity: node_memory_capacity parameter
        :type node_memory_capacity: int (required)

        :param node_storage: node_storage parameter
        :type node_storage: int (optional)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.node_id = node_id
        self.client_token = client_token
        self.node_cpu_count = node_cpu_count
        self.node_memory_capacity = node_memory_capacity
        self.node_storage = node_storage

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
        if self.node_cpu_count is not None:
            result['nodeCpuCount'] = self.node_cpu_count
        if self.node_memory_capacity is not None:
            result['nodeMemoryCapacity'] = self.node_memory_capacity
        if self.node_storage is not None:
            result['nodeStorage'] = self.node_storage
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ChangeShardInstanceConfigurationRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('nodeCpuCount') is not None:
            self.node_cpu_count = m.get('nodeCpuCount')
        if m.get('nodeMemoryCapacity') is not None:
            self.node_memory_capacity = m.get('nodeMemoryCapacity')
        if m.get('nodeStorage') is not None:
            self.node_storage = m.get('nodeStorage')
        return self
