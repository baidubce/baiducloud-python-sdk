"""
Request entity for UpdateRuleRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateRuleRequest(AbstractModel):
    """
    Request entity for UpdateRuleRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        traffic_mirror_rule_id,
        action,
        client_token=None,
        strategy=None,
        description=None,
        direction=None,
        priority=None,
        protocol=None,
        src_ip=None,
        src_port_range=None,
        dest_ip=None,
        dest_port_range=None,
    ):
        """
        Initialize UpdateRuleRequest request entity.

        :param traffic_mirror_rule_id: traffic_mirror_rule_id parameter
        :type traffic_mirror_rule_id: str (required)

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param action: action parameter
        :type action: str (required)

        :param strategy: 规则的采集策略，取值：<br>**allow**：采集网络流量<br>**deny**：不采集网络流量
        :type strategy: str (optional)

        :param description: 流量镜像筛选条件规则的描述，长度1-200
        :type description: str (optional)

        :param direction: 规则方向，取值：<br>**in**：入向<br>**out**：出向
        :type direction: str (optional)

        :param priority: priority parameter
        :type priority: int (optional)

        :param protocol: 规则协议类型，取值tcp、udp、icmp、all
        :type protocol: str (optional)

        :param src_ip: 规则网络流量的源地址网段，IP或者CIDR格式
        :type src_ip: str (optional)

        :param src_port_range: src_port_range parameter
        :type src_port_range: str (optional)

        :param dest_ip: 规则网络流量的目的地址网段，IP或者CIDR格式
        :type dest_ip: str (optional)

        :param dest_port_range: dest_port_range parameter
        :type dest_port_range: str (optional)
        """
        super().__init__()
        self.traffic_mirror_rule_id = traffic_mirror_rule_id
        self.client_token = client_token
        self.action = action
        self.strategy = strategy
        self.description = description
        self.direction = direction
        self.priority = priority
        self.protocol = protocol
        self.src_ip = src_ip
        self.src_port_range = src_port_range
        self.dest_ip = dest_ip
        self.dest_port_range = dest_port_range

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
        if self.strategy is not None:
            result['strategy'] = self.strategy
        if self.description is not None:
            result['description'] = self.description
        if self.direction is not None:
            result['direction'] = self.direction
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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateRuleRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('trafficMirrorRuleId') is not None:
            self.traffic_mirror_rule_id = m.get('trafficMirrorRuleId')
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('direction') is not None:
            self.direction = m.get('direction')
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
        return self
