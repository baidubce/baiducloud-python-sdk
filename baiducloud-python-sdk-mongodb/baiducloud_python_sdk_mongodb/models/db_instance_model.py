"""
DBInstanceModel information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DBInstanceModel(AbstractModel):
    """
    DBInstanceModel
    """

    def __init__(
        self,
        db_instance_id=None,
        connection_string=None,
        db_instance_name=None,
        payment_timing=None,
        db_instance_cpu_count=None,
        db_instance_memory_capacity=None,
        db_instance_storage=None,
        db_instance_type=None,
        db_instance_status=None,
        create_time=None,
        shard_count=None,
        engine_version=None,
        storage_engine=None,
        mongos_count=None,
        voting_member_num=None,
        readonly_node_num=None,
        vpc_id=None,
        port=None,
        subnets=None,
        tags=None,
    ):
        """
        Initialize DBInstanceModel instance.

        :param db_instance_id:
        :type db_instance_id: str (optional)

        :param connection_string:
        :type connection_string: str (optional)

        :param db_instance_name:
        :type db_instance_name: str (optional)

        :param payment_timing:
        :type payment_timing: str (optional)

        :param db_instance_cpu_count:
        :type db_instance_cpu_count: int (optional)

        :param db_instance_memory_capacity:
        :type db_instance_memory_capacity: int (optional)

        :param db_instance_storage:
        :type db_instance_storage: int (optional)

        :param db_instance_type:
        :type db_instance_type: str (optional)

        :param db_instance_status:
        :type db_instance_status: str (optional)

        :param create_time:
        :type create_time: str (optional)

        :param shard_count:
        :type shard_count: str (optional)

        :param engine_version:
        :type engine_version: str (optional)

        :param storage_engine:
        :type storage_engine: str (optional)

        :param mongos_count:
        :type mongos_count: str (optional)

        :param voting_member_num:
        :type voting_member_num: int (optional)

        :param readonly_node_num:
        :type readonly_node_num: int (optional)

        :param vpc_id:
        :type vpc_id: str (optional)

        :param port:
        :type port: str (optional)

        :param subnets:
        :type subnets: List[object] (optional)

        :param tags:
        :type tags: List[object] (optional)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.connection_string = connection_string
        self.db_instance_name = db_instance_name
        self.payment_timing = payment_timing
        self.db_instance_cpu_count = db_instance_cpu_count
        self.db_instance_memory_capacity = db_instance_memory_capacity
        self.db_instance_storage = db_instance_storage
        self.db_instance_type = db_instance_type
        self.db_instance_status = db_instance_status
        self.create_time = create_time
        self.shard_count = shard_count
        self.engine_version = engine_version
        self.storage_engine = storage_engine
        self.mongos_count = mongos_count
        self.voting_member_num = voting_member_num
        self.readonly_node_num = readonly_node_num
        self.vpc_id = vpc_id
        self.port = port
        self.subnets = subnets
        self.tags = tags

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.db_instance_id is not None:
            result['dbInstanceId'] = self.db_instance_id
        if self.connection_string is not None:
            result['connectionString'] = self.connection_string
        if self.db_instance_name is not None:
            result['dbInstanceName'] = self.db_instance_name
        if self.payment_timing is not None:
            result['paymentTiming'] = self.payment_timing
        if self.db_instance_cpu_count is not None:
            result['dbInstanceCpuCount'] = self.db_instance_cpu_count
        if self.db_instance_memory_capacity is not None:
            result['dbInstanceMemoryCapacity'] = self.db_instance_memory_capacity
        if self.db_instance_storage is not None:
            result['dbInstanceStorage'] = self.db_instance_storage
        if self.db_instance_type is not None:
            result['dbInstanceType'] = self.db_instance_type
        if self.db_instance_status is not None:
            result['dbInstanceStatus'] = self.db_instance_status
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.shard_count is not None:
            result['shardCount'] = self.shard_count
        if self.engine_version is not None:
            result['engineVersion'] = self.engine_version
        if self.storage_engine is not None:
            result['storageEngine'] = self.storage_engine
        if self.mongos_count is not None:
            result['mongosCount'] = self.mongos_count
        if self.voting_member_num is not None:
            result['votingMemberNum'] = self.voting_member_num
        if self.readonly_node_num is not None:
            result['readonlyNodeNum'] = self.readonly_node_num
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        if self.port is not None:
            result['port'] = self.port
        if self.subnets is not None:
            result['subnets'] = self.subnets
        if self.tags is not None:
            result['tags'] = self.tags
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DBInstanceModel

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('connectionString') is not None:
            self.connection_string = m.get('connectionString')
        if m.get('dbInstanceName') is not None:
            self.db_instance_name = m.get('dbInstanceName')
        if m.get('paymentTiming') is not None:
            self.payment_timing = m.get('paymentTiming')
        if m.get('dbInstanceCpuCount') is not None:
            self.db_instance_cpu_count = m.get('dbInstanceCpuCount')
        if m.get('dbInstanceMemoryCapacity') is not None:
            self.db_instance_memory_capacity = m.get('dbInstanceMemoryCapacity')
        if m.get('dbInstanceStorage') is not None:
            self.db_instance_storage = m.get('dbInstanceStorage')
        if m.get('dbInstanceType') is not None:
            self.db_instance_type = m.get('dbInstanceType')
        if m.get('dbInstanceStatus') is not None:
            self.db_instance_status = m.get('dbInstanceStatus')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('shardCount') is not None:
            self.shard_count = m.get('shardCount')
        if m.get('engineVersion') is not None:
            self.engine_version = m.get('engineVersion')
        if m.get('storageEngine') is not None:
            self.storage_engine = m.get('storageEngine')
        if m.get('mongosCount') is not None:
            self.mongos_count = m.get('mongosCount')
        if m.get('votingMemberNum') is not None:
            self.voting_member_num = m.get('votingMemberNum')
        if m.get('readonlyNodeNum') is not None:
            self.readonly_node_num = m.get('readonlyNodeNum')
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        if m.get('port') is not None:
            self.port = m.get('port')
        if m.get('subnets') is not None:
            self.subnets = m.get('subnets')
        if m.get('tags') is not None:
            self.tags = m.get('tags')
        return self
