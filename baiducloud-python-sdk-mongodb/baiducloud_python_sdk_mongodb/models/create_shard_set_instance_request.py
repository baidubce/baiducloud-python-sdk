"""
Request entity for CreateShardSetInstanceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_mongodb.models.billing import Billing
from baiducloud_python_sdk_mongodb.models.subnet_model import SubnetModel
from baiducloud_python_sdk_mongodb.models.tag_model import TagModel


class CreateShardSetInstanceRequest(AbstractModel):
    """
    Request entity for CreateShardSetInstanceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        billing,
        storage_engine,
        engine_version,
        client_token=None,
        purchase_count=None,
        db_instance_name=None,
        db_instance_type=None,
        mongos_count=None,
        mongos_cpu_count=None,
        mongos_memory_capacity=None,
        shard_count=None,
        shard_cpu_count=None,
        shard_memory_capacity=None,
        shard_storage=None,
        shard_storage_type=None,
        account_password=None,
        src_db_instance_id=None,
        backup_id=None,
        vpc_id=None,
        subnets=None,
        restore_time=None,
        res_group_id=None,
        tags=None,
    ):
        """
        Initialize CreateShardSetInstanceRequest request entity.

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param billing: billing parameter
        :type billing: Billing (required)

        :param purchase_count: 批量创建实例个数, 目前仅支持一次创建一个；默认1。
        :type purchase_count: int (optional)

        :param db_instance_name: db_instance_name parameter
        :type db_instance_name: str (optional)

        :param storage_engine: 存储引擎。[取值参考](/doc/MONGODB/s/7jwvy6oxh#storageengine)
        :type storage_engine: str (required)

        :param engine_version: 数据库版本。[取值参考](/doc/MONGODB/s/7jwvy6oxh#engineversion)
        :type engine_version: str (required)

        :param db_instance_type: db_instance_type parameter
        :type db_instance_type: str (optional)

        :param mongos_count: Mongos组件数量。创建分片集实例该参数必填。取值范围[2,32]
        :type mongos_count: int (optional)

        :param mongos_cpu_count: mongos_cpu_count parameter
        :type mongos_cpu_count: int (optional)

        :param mongos_memory_capacity: mongos_memory_capacity parameter
        :type mongos_memory_capacity: int (optional)

        :param shard_count: Shard组件数量。创建分片集实例该参数必填。取值范围[2,32]
        :type shard_count: int (optional)

        :param shard_cpu_count: shard_cpu_count parameter
        :type shard_cpu_count: int (optional)

        :param shard_memory_capacity: shard_memory_capacity parameter
        :type shard_memory_capacity: int (optional)

        :param shard_storage: shard_storage parameter
        :type shard_storage: int (optional)

        :param shard_storage_type: shard_storage_type parameter
        :type shard_storage_type: str (optional)

        :param account_password: account_password parameter
        :type account_password: str (optional)

        :param src_db_instance_id: 源实例ID。只有调用本接口用于备份恢复实例时需要配置该参数，同时配置backupId参数。
        :type src_db_instance_id: str (optional)

        :param backup_id: backup_id parameter
        :type backup_id: str (optional)

        :param vpc_id: vpc_id parameter
        :type vpc_id: str (optional)

        :param subnets: subnets parameter
        :type subnets: List[SubnetModel] (optional)

        :param restore_time: restore_time parameter
        :type restore_time: str (optional)

        :param res_group_id: 资源组ID
        :type res_group_id: str (optional)

        :param tags: 指定新创建实例的标签
        :type tags: List[TagModel] (optional)
        """
        super().__init__()
        self.client_token = client_token
        self.billing = billing
        self.purchase_count = purchase_count
        self.db_instance_name = db_instance_name
        self.storage_engine = storage_engine
        self.engine_version = engine_version
        self.db_instance_type = db_instance_type
        self.mongos_count = mongos_count
        self.mongos_cpu_count = mongos_cpu_count
        self.mongos_memory_capacity = mongos_memory_capacity
        self.shard_count = shard_count
        self.shard_cpu_count = shard_cpu_count
        self.shard_memory_capacity = shard_memory_capacity
        self.shard_storage = shard_storage
        self.shard_storage_type = shard_storage_type
        self.account_password = account_password
        self.src_db_instance_id = src_db_instance_id
        self.backup_id = backup_id
        self.vpc_id = vpc_id
        self.subnets = subnets
        self.restore_time = restore_time
        self.res_group_id = res_group_id
        self.tags = tags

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
        if self.billing is not None:
            result['billing'] = self.billing.to_dict()
        if self.purchase_count is not None:
            result['purchaseCount'] = self.purchase_count
        if self.db_instance_name is not None:
            result['dbInstanceName'] = self.db_instance_name
        if self.storage_engine is not None:
            result['storageEngine'] = self.storage_engine
        if self.engine_version is not None:
            result['engineVersion'] = self.engine_version
        if self.db_instance_type is not None:
            result['dbInstanceType'] = self.db_instance_type
        if self.mongos_count is not None:
            result['mongosCount'] = self.mongos_count
        if self.mongos_cpu_count is not None:
            result['mongosCpuCount'] = self.mongos_cpu_count
        if self.mongos_memory_capacity is not None:
            result['mongosMemoryCapacity'] = self.mongos_memory_capacity
        if self.shard_count is not None:
            result['shardCount'] = self.shard_count
        if self.shard_cpu_count is not None:
            result['shardCpuCount'] = self.shard_cpu_count
        if self.shard_memory_capacity is not None:
            result['shardMemoryCapacity'] = self.shard_memory_capacity
        if self.shard_storage is not None:
            result['shardStorage'] = self.shard_storage
        if self.shard_storage_type is not None:
            result['shardStorageType'] = self.shard_storage_type
        if self.account_password is not None:
            result['accountPassword'] = self.account_password
        if self.src_db_instance_id is not None:
            result['srcDbInstanceId'] = self.src_db_instance_id
        if self.backup_id is not None:
            result['backupId'] = self.backup_id
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        if self.subnets is not None:
            result['subnets'] = [i.to_dict() for i in self.subnets]
        if self.restore_time is not None:
            result['restoreTime'] = self.restore_time
        if self.res_group_id is not None:
            result['resGroupId'] = self.res_group_id
        if self.tags is not None:
            result['tags'] = [i.to_dict() for i in self.tags]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateShardSetInstanceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('billing') is not None:
            self.billing = Billing().from_dict(m.get('billing'))
        if m.get('purchaseCount') is not None:
            self.purchase_count = m.get('purchaseCount')
        if m.get('dbInstanceName') is not None:
            self.db_instance_name = m.get('dbInstanceName')
        if m.get('storageEngine') is not None:
            self.storage_engine = m.get('storageEngine')
        if m.get('engineVersion') is not None:
            self.engine_version = m.get('engineVersion')
        if m.get('dbInstanceType') is not None:
            self.db_instance_type = m.get('dbInstanceType')
        if m.get('mongosCount') is not None:
            self.mongos_count = m.get('mongosCount')
        if m.get('mongosCpuCount') is not None:
            self.mongos_cpu_count = m.get('mongosCpuCount')
        if m.get('mongosMemoryCapacity') is not None:
            self.mongos_memory_capacity = m.get('mongosMemoryCapacity')
        if m.get('shardCount') is not None:
            self.shard_count = m.get('shardCount')
        if m.get('shardCpuCount') is not None:
            self.shard_cpu_count = m.get('shardCpuCount')
        if m.get('shardMemoryCapacity') is not None:
            self.shard_memory_capacity = m.get('shardMemoryCapacity')
        if m.get('shardStorage') is not None:
            self.shard_storage = m.get('shardStorage')
        if m.get('shardStorageType') is not None:
            self.shard_storage_type = m.get('shardStorageType')
        if m.get('accountPassword') is not None:
            self.account_password = m.get('accountPassword')
        if m.get('srcDbInstanceId') is not None:
            self.src_db_instance_id = m.get('srcDbInstanceId')
        if m.get('backupId') is not None:
            self.backup_id = m.get('backupId')
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        if m.get('subnets') is not None:
            self.subnets = [SubnetModel().from_dict(i) for i in m.get('subnets')]
        if m.get('restoreTime') is not None:
            self.restore_time = m.get('restoreTime')
        if m.get('resGroupId') is not None:
            self.res_group_id = m.get('resGroupId')
        if m.get('tags') is not None:
            self.tags = [TagModel().from_dict(i) for i in m.get('tags')]
        return self
