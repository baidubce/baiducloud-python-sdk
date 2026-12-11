"""
TrafficMirrorSession information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TrafficMirrorSession(AbstractModel):
    """
    TrafficMirrorSession
    """

    def __init__(
        self,
        traffic_mirror_session_id=None,
        name=None,
        description=None,
        status=None,
        source_type=None,
        source_id=None,
        source_root_id=None,
        dest_type=None,
        dest_id=None,
        traffic_mirror_rule_group_id=None,
        vni=None,
        packet_length=None,
        created_time=None,
    ):
        """
        Initialize TrafficMirrorSession instance.

        :param traffic_mirror_session_id: 流量镜像会话的ID
        :type traffic_mirror_session_id: str (optional)

        :param name: 流量镜像会话的名称
        :type name: str (optional)

        :param description: 流量镜像会话的描述
        :type description: str (optional)

        :param status: 流量镜像会话的状态，“running”表示启用，“paused”表示暂停
        :type status: str (optional)

        :param source_type: source_type attribute
        :type source_type: str (optional)

        :param source_id: 流量镜像源实例ID
        :type source_id: str (optional)

        :param source_root_id: 流量镜像源所属实例ID，仅当sourceType为peerconn或csn时有值
        :type source_root_id: str (optional)

        :param dest_type: 流量镜像会话目的类型
        :type dest_type: str (optional)

        :param dest_id: 流量镜像会话目的实例ID
        :type dest_id: str (optional)

        :param traffic_mirror_rule_group_id: 筛选条件ID
        :type traffic_mirror_rule_group_id: str (optional)

        :param vni: VXLAN Network Identifier，用来区分不同的镜像流量
        :type vni: int (optional)

        :param packet_length: 数据包长度，镜像的每个数据包中的字节数，0代表全部字节
        :type packet_length: int (optional)

        :param created_time: 流量镜像会话创建时间
        :type created_time: str (optional)
        """
        super().__init__()
        self.traffic_mirror_session_id = traffic_mirror_session_id
        self.name = name
        self.description = description
        self.status = status
        self.source_type = source_type
        self.source_id = source_id
        self.source_root_id = source_root_id
        self.dest_type = dest_type
        self.dest_id = dest_id
        self.traffic_mirror_rule_group_id = traffic_mirror_rule_group_id
        self.vni = vni
        self.packet_length = packet_length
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
        if self.traffic_mirror_session_id is not None:
            result['trafficMirrorSessionId'] = self.traffic_mirror_session_id
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.status is not None:
            result['status'] = self.status
        if self.source_type is not None:
            result['sourceType'] = self.source_type
        if self.source_id is not None:
            result['sourceId'] = self.source_id
        if self.source_root_id is not None:
            result['sourceRootId'] = self.source_root_id
        if self.dest_type is not None:
            result['destType'] = self.dest_type
        if self.dest_id is not None:
            result['destId'] = self.dest_id
        if self.traffic_mirror_rule_group_id is not None:
            result['trafficMirrorRuleGroupId'] = self.traffic_mirror_rule_group_id
        if self.vni is not None:
            result['vni'] = self.vni
        if self.packet_length is not None:
            result['packetLength'] = self.packet_length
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
        :rtype: TrafficMirrorSession

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('trafficMirrorSessionId') is not None:
            self.traffic_mirror_session_id = m.get('trafficMirrorSessionId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')
        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')
        if m.get('sourceRootId') is not None:
            self.source_root_id = m.get('sourceRootId')
        if m.get('destType') is not None:
            self.dest_type = m.get('destType')
        if m.get('destId') is not None:
            self.dest_id = m.get('destId')
        if m.get('trafficMirrorRuleGroupId') is not None:
            self.traffic_mirror_rule_group_id = m.get('trafficMirrorRuleGroupId')
        if m.get('vni') is not None:
            self.vni = m.get('vni')
        if m.get('packetLength') is not None:
            self.packet_length = m.get('packetLength')
        if m.get('createdTime') is not None:
            self.created_time = m.get('createdTime')
        return self
