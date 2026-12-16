"""
Request entity for AddReadOnlyNodesToReplicaSetInstancesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_mongodb.models.subnet_model import SubnetModel


class AddReadOnlyNodesToReplicaSetInstancesRequest(AbstractModel):
    """
    Request entity for AddReadOnlyNodesToReplicaSetInstancesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, readonly_node_num, client_token=None, subnet=None):
        """
        Initialize AddReadOnlyNodesToReplicaSetInstancesRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param readonly_node_num: 只读节点添加个数。待添加只读节点个数加上该实例已有只读节点个数不能超过5个
        :type readonly_node_num: int (required)

        :param subnet: subnet parameter
        :type subnet: SubnetModel (optional)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.client_token = client_token
        self.readonly_node_num = readonly_node_num
        self.subnet = subnet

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
        if self.readonly_node_num is not None:
            result['readonlyNodeNum'] = self.readonly_node_num
        if self.subnet is not None:
            result['subnet'] = self.subnet.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AddReadOnlyNodesToReplicaSetInstancesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('readonlyNodeNum') is not None:
            self.readonly_node_num = m.get('readonlyNodeNum')
        if m.get('subnet') is not None:
            self.subnet = SubnetModel().from_dict(m.get('subnet'))
        return self
