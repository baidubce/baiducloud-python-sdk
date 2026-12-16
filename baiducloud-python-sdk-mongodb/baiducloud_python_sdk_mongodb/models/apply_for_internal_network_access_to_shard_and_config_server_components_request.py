"""
Request entity for ApplyForInternalNetworkAccessToShardAndConfigServerComponentsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ApplyForInternalNetworkAccessToShardAndConfigServerComponentsRequest(AbstractModel):
    """
    Request entity for ApplyForInternalNetworkAccessToShardAndConfigServerComponentsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, db_instance_id, node_ids, account_password=None):
        """
        Initialize ApplyForInternalNetworkAccessToShardAndConfigServerComponentsRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param db_instance_id: 数据库实例 ID，建议与 Path 中的`instanceId` 保持一致。
        :type db_instance_id: str (required)

        :param node_ids: 需要申请内网访问的 Shard 或 Config Server 组件短 ID 列表。
        :type node_ids: List[str] (required)

        :param account_password: 组件账号密码。申请 Config Server 内网访问时可传入；传入后后端会解密并校验密码格式。
        :type account_password: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.db_instance_id = db_instance_id
        self.node_ids = node_ids
        self.account_password = account_password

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
        if self.db_instance_id is not None:
            result['dbInstanceId'] = self.db_instance_id
        if self.node_ids is not None:
            result['nodeIds'] = self.node_ids
        if self.account_password is not None:
            result['accountPassword'] = self.account_password
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ApplyForInternalNetworkAccessToShardAndConfigServerComponentsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('nodeIds') is not None:
            self.node_ids = m.get('nodeIds')
        if m.get('accountPassword') is not None:
            self.account_password = m.get('accountPassword')
        return self
