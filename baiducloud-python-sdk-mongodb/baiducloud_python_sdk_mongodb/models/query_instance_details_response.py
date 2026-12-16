"""
Request entity for QueryInstanceDetailsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_mongodb.models.log_service_model import LogServiceModel
from baiducloud_python_sdk_mongodb.models.member import Member
from baiducloud_python_sdk_mongodb.models.subnet_model import SubnetModel
from baiducloud_python_sdk_mongodb.models.tag_model import TagModel


class QueryInstanceDetailsResponse(BceResponse):
    """
    QueryInstanceDetailsResponse
    """

    def __init__(
        self,
        db_instance_id=None,
        db_instance_name=None,
        connection_string=None,
        port=None,
        engine_version=None,
        storage_engine=None,
        db_instance_cpu_count=None,
        db_instance_memory_capacity=None,
        db_instance_storage=None,
        db_instance_storage_type=None,
        db_instance_type=None,
        mongos_count=None,
        shard_count=None,
        mongos_list=None,
        shard_list=None,
        voting_member_num=None,
        readonly_node_num=None,
        db_instance_status=None,
        create_time=None,
        expire_time=None,
        vpc_id=None,
        public_connection_string=None,
        public_readonly_connection_string=None,
        read_only_node_connection_string=None,
        payment_timing=None,
        log_service_status=None,
        members=None,
        subnets=None,
        tags=None,
    ):
        """
        Initialize QueryInstanceDetailsResponse response.

        :param db_instance_id: 实例ID
        :type db_instance_id: str (optional)

        :param db_instance_name: 数据库实例名
        :type db_instance_name: str (optional)

        :param connection_string: 数据库连接地址
        :type connection_string: str (optional)

        :param port: 数据库连接端口
        :type port: str (optional)

        :param engine_version: 数据库引擎版本。[具体参见](/doc/MONGODB/s/7jwvy6oxh#engineversion)
        :type engine_version: str (optional)

        :param storage_engine: 存储引擎。[具体参见](/doc/MONGODB/s/7jwvy6oxh#storageengine)
        :type storage_engine: str (optional)

        :param db_instance_cpu_count: 副本集实例CPU规格
        :type db_instance_cpu_count: int (optional)

        :param db_instance_memory_capacity: 副本集实例内存规格，单位GB
        :type db_instance_memory_capacity: int (optional)

        :param db_instance_storage: 副本集实例存储规格，单位GB
        :type db_instance_storage: int (optional)

        :param db_instance_storage_type: 副本集实例存储类型。[具体参见](/doc/MONGODB/s/7jwvy6oxh#storagetype)
        :type db_instance_storage_type: str (optional)

        :param db_instance_type: 实例类型。[具体参见](/doc/MONGODB/s/7jwvy6oxh#instancetype)
        :type db_instance_type: str (optional)

        :param mongos_count: Mongos组件数量
        :type mongos_count: int (optional)

        :param shard_count: Shard组件数量
        :type shard_count: int (optional)

        :param mongos_list: mongos_list field
        :type mongos_list: object (optional)

        :param shard_list: shard_list field
        :type shard_list: object (optional)

        :param voting_member_num: 副本集实例投票节点数量
        :type voting_member_num: int (optional)

        :param readonly_node_num: 副本集实例只读节点数量
        :type readonly_node_num: int (optional)

        :param db_instance_status: 实例状态。参见[实例状态表](/doc/MONGODB/s/7jwvy6oxh#instancestatus)
        :type db_instance_status: str (optional)

        :param create_time: 实例创建时间
        :type create_time: datetime (optional)

        :param expire_time: 实例到期时间
        :type expire_time: datetime (optional)

        :param vpc_id: 实例所属VPC的ID
        :type vpc_id: str (optional)

        :param public_connection_string: 公网地址连接串
        :type public_connection_string: str (optional)

        :param public_readonly_connection_string: 只读节点的公网地址连接串，副本集有效
        :type public_readonly_connection_string: str (optional)

        :param read_only_node_connection_string: 只读节点的内网地址连接串，副本集有效
        :type read_only_node_connection_string: str (optional)

        :param payment_timing: payment_timing field
        :type payment_timing: str (optional)

        :param log_service_status: log_service_status field
        :type log_service_status: LogServiceModel (optional)

        :param members: members field
        :type members: Member (optional)

        :param subnets: subnets field
        :type subnets: SubnetModel (optional)

        :param tags: tags field
        :type tags: TagModel (optional)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.db_instance_name = db_instance_name
        self.connection_string = connection_string
        self.port = port
        self.engine_version = engine_version
        self.storage_engine = storage_engine
        self.db_instance_cpu_count = db_instance_cpu_count
        self.db_instance_memory_capacity = db_instance_memory_capacity
        self.db_instance_storage = db_instance_storage
        self.db_instance_storage_type = db_instance_storage_type
        self.db_instance_type = db_instance_type
        self.mongos_count = mongos_count
        self.shard_count = shard_count
        self.mongos_list = mongos_list
        self.shard_list = shard_list
        self.voting_member_num = voting_member_num
        self.readonly_node_num = readonly_node_num
        self.db_instance_status = db_instance_status
        self.create_time = create_time
        self.expire_time = expire_time
        self.vpc_id = vpc_id
        self.public_connection_string = public_connection_string
        self.public_readonly_connection_string = public_readonly_connection_string
        self.read_only_node_connection_string = read_only_node_connection_string
        self.payment_timing = payment_timing
        self.log_service_status = log_service_status
        self.members = members
        self.subnets = subnets
        self.tags = tags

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
        if self.db_instance_id is not None:
            result['dbInstanceId'] = self.db_instance_id
        if self.db_instance_name is not None:
            result['dbInstanceName'] = self.db_instance_name
        if self.connection_string is not None:
            result['connectionString'] = self.connection_string
        if self.port is not None:
            result['port'] = self.port
        if self.engine_version is not None:
            result['engineVersion'] = self.engine_version
        if self.storage_engine is not None:
            result['storageEngine'] = self.storage_engine
        if self.db_instance_cpu_count is not None:
            result['dbInstanceCpuCount'] = self.db_instance_cpu_count
        if self.db_instance_memory_capacity is not None:
            result['dbInstanceMemoryCapacity'] = self.db_instance_memory_capacity
        if self.db_instance_storage is not None:
            result['dbInstanceStorage'] = self.db_instance_storage
        if self.db_instance_storage_type is not None:
            result['dbInstanceStorageType'] = self.db_instance_storage_type
        if self.db_instance_type is not None:
            result['dbInstanceType'] = self.db_instance_type
        if self.mongos_count is not None:
            result['mongosCount'] = self.mongos_count
        if self.shard_count is not None:
            result['shardCount'] = self.shard_count
        if self.mongos_list is not None:
            result['mongosList'] = self.mongos_list
        if self.shard_list is not None:
            result['shardList'] = self.shard_list
        if self.voting_member_num is not None:
            result['votingMemberNum'] = self.voting_member_num
        if self.readonly_node_num is not None:
            result['readonlyNodeNum'] = self.readonly_node_num
        if self.db_instance_status is not None:
            result['dbInstanceStatus'] = self.db_instance_status
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.expire_time is not None:
            result['expireTime'] = self.expire_time
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        if self.public_connection_string is not None:
            result['publicConnectionString'] = self.public_connection_string
        if self.public_readonly_connection_string is not None:
            result['publicReadonlyConnectionString'] = self.public_readonly_connection_string
        if self.read_only_node_connection_string is not None:
            result['readOnlyNodeConnectionString'] = self.read_only_node_connection_string
        if self.payment_timing is not None:
            result['paymentTiming'] = self.payment_timing
        if self.log_service_status is not None:
            result['logServiceStatus'] = self.log_service_status.to_dict()
        if self.members is not None:
            result['members'] = self.members.to_dict()
        if self.subnets is not None:
            result['subnets'] = self.subnets.to_dict()
        if self.tags is not None:
            result['tags'] = self.tags.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryInstanceDetailsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('dbInstanceName') is not None:
            self.db_instance_name = m.get('dbInstanceName')
        if m.get('connectionString') is not None:
            self.connection_string = m.get('connectionString')
        if m.get('port') is not None:
            self.port = m.get('port')
        if m.get('engineVersion') is not None:
            self.engine_version = m.get('engineVersion')
        if m.get('storageEngine') is not None:
            self.storage_engine = m.get('storageEngine')
        if m.get('dbInstanceCpuCount') is not None:
            self.db_instance_cpu_count = m.get('dbInstanceCpuCount')
        if m.get('dbInstanceMemoryCapacity') is not None:
            self.db_instance_memory_capacity = m.get('dbInstanceMemoryCapacity')
        if m.get('dbInstanceStorage') is not None:
            self.db_instance_storage = m.get('dbInstanceStorage')
        if m.get('dbInstanceStorageType') is not None:
            self.db_instance_storage_type = m.get('dbInstanceStorageType')
        if m.get('dbInstanceType') is not None:
            self.db_instance_type = m.get('dbInstanceType')
        if m.get('mongosCount') is not None:
            self.mongos_count = m.get('mongosCount')
        if m.get('shardCount') is not None:
            self.shard_count = m.get('shardCount')
        if m.get('mongosList') is not None:
            self.mongos_list = m.get('mongosList')
        if m.get('shardList') is not None:
            self.shard_list = m.get('shardList')
        if m.get('votingMemberNum') is not None:
            self.voting_member_num = m.get('votingMemberNum')
        if m.get('readonlyNodeNum') is not None:
            self.readonly_node_num = m.get('readonlyNodeNum')
        if m.get('dbInstanceStatus') is not None:
            self.db_instance_status = m.get('dbInstanceStatus')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('expireTime') is not None:
            self.expire_time = m.get('expireTime')
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        if m.get('publicConnectionString') is not None:
            self.public_connection_string = m.get('publicConnectionString')
        if m.get('publicReadonlyConnectionString') is not None:
            self.public_readonly_connection_string = m.get('publicReadonlyConnectionString')
        if m.get('readOnlyNodeConnectionString') is not None:
            self.read_only_node_connection_string = m.get('readOnlyNodeConnectionString')
        if m.get('paymentTiming') is not None:
            self.payment_timing = m.get('paymentTiming')
        if m.get('logServiceStatus') is not None:
            self.log_service_status = LogServiceModel().from_dict(m.get('logServiceStatus'))
        if m.get('members') is not None:
            self.members = Member().from_dict(m.get('members'))
        if m.get('subnets') is not None:
            self.subnets = SubnetModel().from_dict(m.get('subnets'))
        if m.get('tags') is not None:
            self.tags = TagModel().from_dict(m.get('tags'))
        return self
