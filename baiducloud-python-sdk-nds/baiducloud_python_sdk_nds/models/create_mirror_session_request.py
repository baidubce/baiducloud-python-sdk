"""
Request entity for CreateMirrorSessionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateMirrorSessionRequest(AbstractModel):
    """
    Request entity for CreateMirrorSessionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        name,
        source_type,
        source_id,
        dest_type,
        dest_id,
        traffic_mirror_rule_group_id,
        client_token=None,
        description=None,
        source_root_id=None,
        vni=None,
        packet_length=None,
    ):
        """
        Initialize CreateMirrorSessionRequest request entity.

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param name: 流量镜像会话的名称，限制：大小写字母、数字，中文以及-_/.特殊字符，必须以字母、中文开头，长度1-65
        :type name: str (required)

        :param description: 流量镜像会话的描述，长度1-200
        :type description: str (optional)

        :param source_type: source_type parameter
        :type source_type: str (required)

        :param source_id: source_id parameter
        :type source_id: str (required)

        :param source_root_id: source_root_id parameter
        :type source_root_id: str (optional)

        :param dest_type: 流量镜像会话目的类型，目前仅支持取值“blb”
        :type dest_type: str (required)

        :param dest_id: 流量镜像会话目的实例ID
        :type dest_id: str (required)

        :param traffic_mirror_rule_group_id: 筛选条件ID
        :type traffic_mirror_rule_group_id: str (required)

        :param vni: vni parameter
        :type vni: int (optional)

        :param packet_length: 数据包长度，镜像的每个数据包中的字节数，取值范围100~1500；如果未指定，将镜像整个数据包
        :type packet_length: int (optional)
        """
        super().__init__()
        self.client_token = client_token
        self.name = name
        self.description = description
        self.source_type = source_type
        self.source_id = source_id
        self.source_root_id = source_root_id
        self.dest_type = dest_type
        self.dest_id = dest_id
        self.traffic_mirror_rule_group_id = traffic_mirror_rule_group_id
        self.vni = vni
        self.packet_length = packet_length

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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateMirrorSessionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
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
        return self
