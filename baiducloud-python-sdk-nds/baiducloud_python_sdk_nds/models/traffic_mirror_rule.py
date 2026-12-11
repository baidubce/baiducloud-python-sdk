"""
TrafficMirrorRule information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TrafficMirrorRule(AbstractModel):
    """
    TrafficMirrorRule
    """

    def __init__(
        self,
        traffic_mirror_rule_id=None,
        strategy=None,
        description=None,
        direction=None,
        ip_version=None,
        priority=None,
        protocol=None,
        src_ip=None,
        src_port_range=None,
        dest_ip=None,
        dest_port_range=None,
        created_time=None,
    ):
        """
        Initialize TrafficMirrorRule instance.

        :param traffic_mirror_rule_id: 流量镜像筛选条件规则ID
        :type traffic_mirror_rule_id: str (optional)

        :param strategy: 规则的采集策略，取值：<br>**allow**：采集网络流量<br>**deny**：不采集网络流量
        :type strategy: str (optional)

        :param description: 流量镜像筛选条件规则的描述
        :type description: str (optional)

        :param direction: 规则方向，取值：<br>**in**：入向<br>**out**：出向
        :type direction: str (optional)

        :param ip_version: 网络类型，目前只支持取值4，表示IPv4
        :type ip_version: int (optional)

        :param priority: priority attribute
        :type priority: int (optional)

        :param protocol: 规则协议类型，取值tcp、udp、icmp、all
        :type protocol: str (optional)

        :param src_ip: 规则网络流量的源地址网段，IP或者CIDR格式
        :type src_ip: str (optional)

        :param src_port_range: src_port_range attribute
        :type src_port_range: str (optional)

        :param dest_ip: 规则网络流量的目的地址网段，IP或者CIDR格式
        :type dest_ip: str (optional)

        :param dest_port_range: dest_port_range attribute
        :type dest_port_range: str (optional)

        :param created_time: 规则创建时间
        :type created_time: str (optional)
        """
        super().__init__()
        self.traffic_mirror_rule_id = traffic_mirror_rule_id
        self.strategy = strategy
        self.description = description
        self.direction = direction
        self.ip_version = ip_version
        self.priority = priority
        self.protocol = protocol
        self.src_ip = src_ip
        self.src_port_range = src_port_range
        self.dest_ip = dest_ip
        self.dest_port_range = dest_port_range
        self.created_time = created_time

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
        if self.traffic_mirror_rule_id is not None:
            result['trafficMirrorRuleId'] = self.traffic_mirror_rule_id
        if self.strategy is not None:
            result['strategy'] = self.strategy
        if self.description is not None:
            result['description'] = self.description
        if self.direction is not None:
            result['direction'] = self.direction
        if self.ip_version is not None:
            result['ipVersion'] = self.ip_version
        if self.priority is not None:
            result['priority'] = self.priority
        if self.protocol is not None:
            result['protocol'] = self.protocol
        if self.src_ip is not None:
            result['srcIp'] = self.src_ip
        if self.src_port_range is not None:
            result['srcPortRange'] = self.src_port_range
        if self.dest_ip is not None:
            result['destIp'] = self.dest_ip
        if self.dest_port_range is not None:
            result['destPortRange'] = self.dest_port_range
        if self.created_time is not None:
            result['createdTime'] = self.created_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TrafficMirrorRule

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('trafficMirrorRuleId') is not None:
            self.traffic_mirror_rule_id = m.get('trafficMirrorRuleId')
        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('direction') is not None:
            self.direction = m.get('direction')
        if m.get('ipVersion') is not None:
            self.ip_version = m.get('ipVersion')
        if m.get('priority') is not None:
            self.priority = m.get('priority')
        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')
        if m.get('srcIp') is not None:
            self.src_ip = m.get('srcIp')
        if m.get('srcPortRange') is not None:
            self.src_port_range = m.get('srcPortRange')
        if m.get('destIp') is not None:
            self.dest_ip = m.get('destIp')
        if m.get('destPortRange') is not None:
            self.dest_port_range = m.get('destPortRange')
        if m.get('createdTime') is not None:
            self.created_time = m.get('createdTime')
        return self
