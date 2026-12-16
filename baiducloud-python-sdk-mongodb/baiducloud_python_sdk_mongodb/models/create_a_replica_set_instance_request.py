"""
Request entity for CreateAReplicaSetInstanceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_mongodb.models.billing import Billing
from baiducloud_python_sdk_mongodb.models.subnet_model import SubnetModel
from baiducloud_python_sdk_mongodb.models.tag_model import TagModel


class CreateAReplicaSetInstanceRequest(AbstractModel):
    """
    Request entity for CreateAReplicaSetInstanceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        billing,
        storage_engine,
        engine_version,
        db_instance_cpu_count,
        db_instance_memory_capacity,
        db_instance_storage,
        voting_member_num,
        readonly_node_num,
        client_token=None,
        purchase_count=None,
        db_instance_name=None,
        db_instance_type=None,
        account_password=None,
        db_instance_storage_type=None,
        src_db_instance_id=None,
        backup_id=None,
        vpc_id=None,
        subnets=None,
        restore_time=None,
        res_group_id=None,
        tags=None,
    ):
        """
        Initialize CreateAReplicaSetInstanceRequest request entity.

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

        :param db_instance_cpu_count: db_instance_cpu_count parameter
        :type db_instance_cpu_count: int (required)

        :param db_instance_memory_capacity: db_instance_memory_capacity parameter
        :type db_instance_memory_capacity: int (required)

        :param db_instance_storage: db_instance_storage parameter
        :type db_instance_storage: int (required)

        :param account_password: account_password parameter
        :type account_password: str (optional)

        :param db_instance_storage_type: db_instance_storage_type parameter
        :type db_instance_storage_type: str (optional)

        :param voting_member_num: 副本集实例投票节点数量。取值为1、2、3、5、7。默认为3，取值为1表示单节点实例，不具备高可用能力。
        :type voting_member_num: int (required)

        :param readonly_node_num: 副本集实例只读节点数量。默认为0，最多可创建5个只读节点，针对三节点的副本集有效。
        :type readonly_node_num: int (required)

        :param src_db_instance_id: 源实例ID。只有调用本接口用于备份恢复实例时需要配置该参数，同时配置backupId参数。
        :type src_db_instance_id: str (optional)

        :param backup_id: backup_id parameter
        :type backup_id: str (optional)

        :param vpc_id: vpc_id parameter
        :type vpc_id: str (optional)

        :param subnets: subnets parameter
        :type subnets: SubnetModel (optional)

        :param restore_time: restore_time parameter
        :type restore_time: str (optional)

        :param res_group_id: 资源组ID
        :type res_group_id: str (optional)

        :param tags: tags parameter
        :type tags: TagModel (optional)
        """
        super().__init__()
        self.client_token = client_token
        self.billing = billing
        self.purchase_count = purchase_count
        self.db_instance_name = db_instance_name
        self.storage_engine = storage_engine
        self.engine_version = engine_version
        self.db_instance_type = db_instance_type
        self.db_instance_cpu_count = db_instance_cpu_count
        self.db_instance_memory_capacity = db_instance_memory_capacity
        self.db_instance_storage = db_instance_storage
        self.account_password = account_password
        self.db_instance_storage_type = db_instance_storage_type
        self.voting_member_num = voting_member_num
        self.readonly_node_num = readonly_node_num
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
        if self.db_instance_cpu_count is not None:
            result['dbInstanceCpuCount'] = self.db_instance_cpu_count
        if self.db_instance_memory_capacity is not None:
            result['dbInstanceMemoryCapacity'] = self.db_instance_memory_capacity
        if self.db_instance_storage is not None:
            result['dbInstanceStorage'] = self.db_instance_storage
        if self.account_password is not None:
            result['accountPassword'] = self.account_password
        if self.db_instance_storage_type is not None:
            result['dbInstanceStorageType'] = self.db_instance_storage_type
        if self.voting_member_num is not None:
            result['votingMemberNum'] = self.voting_member_num
        if self.readonly_node_num is not None:
            result['readonlyNodeNum'] = self.readonly_node_num
        if self.src_db_instance_id is not None:
            result['srcDbInstanceId'] = self.src_db_instance_id
        if self.backup_id is not None:
            result['backupId'] = self.backup_id
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        if self.subnets is not None:
            result['subnets'] = self.subnets.to_dict()
        if self.restore_time is not None:
            result['restoreTime'] = self.restore_time
        if self.res_group_id is not None:
            result['resGroupId'] = self.res_group_id
        if self.tags is not None:
            result['tags'] = self.tags.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateAReplicaSetInstanceRequest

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
        if m.get('dbInstanceCpuCount') is not None:
            self.db_instance_cpu_count = m.get('dbInstanceCpuCount')
        if m.get('dbInstanceMemoryCapacity') is not None:
            self.db_instance_memory_capacity = m.get('dbInstanceMemoryCapacity')
        if m.get('dbInstanceStorage') is not None:
            self.db_instance_storage = m.get('dbInstanceStorage')
        if m.get('accountPassword') is not None:
            self.account_password = m.get('accountPassword')
        if m.get('dbInstanceStorageType') is not None:
            self.db_instance_storage_type = m.get('dbInstanceStorageType')
        if m.get('votingMemberNum') is not None:
            self.voting_member_num = m.get('votingMemberNum')
        if m.get('readonlyNodeNum') is not None:
            self.readonly_node_num = m.get('readonlyNodeNum')
        if m.get('srcDbInstanceId') is not None:
            self.src_db_instance_id = m.get('srcDbInstanceId')
        if m.get('backupId') is not None:
            self.backup_id = m.get('backupId')
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        if m.get('subnets') is not None:
            self.subnets = SubnetModel().from_dict(m.get('subnets'))
        if m.get('restoreTime') is not None:
            self.restore_time = m.get('restoreTime')
        if m.get('resGroupId') is not None:
            self.res_group_id = m.get('resGroupId')
        if m.get('tags') is not None:
            self.tags = TagModel().from_dict(m.get('tags'))
        return self
