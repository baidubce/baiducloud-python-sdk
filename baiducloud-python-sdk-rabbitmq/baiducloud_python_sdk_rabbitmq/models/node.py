"""
Node information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Node(AbstractModel):
    """
    Node
    """

    def __init__(self, broker_id=None, node_id=None, state=None, internal_ip=None, zone_name=None):
        """
        Initialize Node instance.

        :param broker_id: 节点在集群内的编号。
        :type broker_id: int (optional)

        :param node_id: 节点 ID。
        :type node_id: str (optional)

        :param state: 节点当前状态，`NEW` 表示新建，`ALIVE` 表示存活，`DEAD` 表示已停止，`LOST` 表示失联。
        :type state: str (optional)

        :param internal_ip: 节点内网 IP。
        :type internal_ip: str (optional)

        :param zone_name: zone_name attribute
        :type zone_name: str (optional)
        """
        super().__init__()
        self.broker_id = broker_id
        self.node_id = node_id
        self.state = state
        self.internal_ip = internal_ip
        self.zone_name = zone_name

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
        if self.broker_id is not None:
            result['brokerId'] = self.broker_id
        if self.node_id is not None:
            result['nodeId'] = self.node_id
        if self.state is not None:
            result['state'] = self.state
        if self.internal_ip is not None:
            result['internalIp'] = self.internal_ip
        if self.zone_name is not None:
            result['zoneName'] = self.zone_name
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
        if m.get('brokerId') is not None:
            self.broker_id = m.get('brokerId')
        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('internalIp') is not None:
            self.internal_ip = m.get('internalIp')
        if m.get('zoneName') is not None:
            self.zone_name = m.get('zoneName')
        return self
