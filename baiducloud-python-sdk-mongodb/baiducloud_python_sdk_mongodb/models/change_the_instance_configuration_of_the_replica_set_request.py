"""
Request entity for ChangeTheInstanceConfigurationOfTheReplicaSetRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ChangeTheInstanceConfigurationOfTheReplicaSetRequest(AbstractModel):
    """
    Request entity for ChangeTheInstanceConfigurationOfTheReplicaSetRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        db_instance_id,
        db_instance_cpu_count,
        db_instance_memory_capacity,
        db_instance_storage,
        client_token=None,
        voting_member_num=None,
    ):
        """
        Initialize ChangeTheInstanceConfigurationOfTheReplicaSetRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param db_instance_cpu_count: db_instance_cpu_count parameter
        :type db_instance_cpu_count: int (required)

        :param db_instance_memory_capacity: db_instance_memory_capacity parameter
        :type db_instance_memory_capacity: int (required)

        :param db_instance_storage: db_instance_storage parameter
        :type db_instance_storage: int (required)

        :param voting_member_num: voting_member_num parameter
        :type voting_member_num: int (optional)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.client_token = client_token
        self.db_instance_cpu_count = db_instance_cpu_count
        self.db_instance_memory_capacity = db_instance_memory_capacity
        self.db_instance_storage = db_instance_storage
        self.voting_member_num = voting_member_num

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
        if self.db_instance_cpu_count is not None:
            result['dbInstanceCpuCount'] = self.db_instance_cpu_count
        if self.db_instance_memory_capacity is not None:
            result['dbInstanceMemoryCapacity'] = self.db_instance_memory_capacity
        if self.db_instance_storage is not None:
            result['dbInstanceStorage'] = self.db_instance_storage
        if self.voting_member_num is not None:
            result['votingMemberNum'] = self.voting_member_num
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ChangeTheInstanceConfigurationOfTheReplicaSetRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('dbInstanceCpuCount') is not None:
            self.db_instance_cpu_count = m.get('dbInstanceCpuCount')
        if m.get('dbInstanceMemoryCapacity') is not None:
            self.db_instance_memory_capacity = m.get('dbInstanceMemoryCapacity')
        if m.get('dbInstanceStorage') is not None:
            self.db_instance_storage = m.get('dbInstanceStorage')
        if m.get('votingMemberNum') is not None:
            self.voting_member_num = m.get('votingMemberNum')
        return self
