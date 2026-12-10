"""
Node information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Node(AbstractModel):
    """
    Node
    """

    def __init__(self, id=None, resource_type=None, node_status=None, data=None):
        """
        Initialize Node instance.

        :param id: 节点资源ID
        :type id: str (optional)

        :param resource_type: 节点资源类型
        :type resource_type: str (optional)

        :param node_status: 节点状态级别，<br/>取值：`SUCCESS`（正常）、`FAILED`（失败）、`UNKNOWN`（错误）
        :type node_status: str (optional)

        :param data: 节点详细信息
        :type data: str (optional)
        """
        super().__init__()
        self.id = id
        self.resource_type = resource_type
        self.node_status = node_status
        self.data = data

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
        if self.id is not None:
            result['id'] = self.id
        if self.resource_type is not None:
            result['resourceType'] = self.resource_type
        if self.node_status is not None:
            result['nodeStatus'] = self.node_status
        if self.data is not None:
            result['data'] = self.data
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Node

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')
        if m.get('nodeStatus') is not None:
            self.node_status = m.get('nodeStatus')
        if m.get('data') is not None:
            self.data = m.get('data')
        return self
