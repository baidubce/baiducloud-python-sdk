"""
Request entity for UpdateTrafficImageSessionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateTrafficImageSessionRequest(AbstractModel):
    """
    Request entity for UpdateTrafficImageSessionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        traffic_mirror_session_id,
        action,
        client_token=None,
        name=None,
        description=None,
        traffic_mirror_rule_group_id=None,
        vni=None,
        packet_length=None,
    ):
        """
        Initialize UpdateTrafficImageSessionRequest request entity.

        :param traffic_mirror_session_id: traffic_mirror_session_id parameter
        :type traffic_mirror_session_id: str (required)

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param action: action parameter
        :type action: str (required)

        :param name: 流量镜像会话的名称，限制：大小写字母、数字，中文以及-_/.特殊字符，必须以字母、中文开头，长度1-65
        :type name: str (optional)

        :param description: 流量镜像会话的描述，长度1-200
        :type description: str (optional)

        :param traffic_mirror_rule_group_id: 筛选条件ID
        :type traffic_mirror_rule_group_id: str (optional)

        :param vni: VXLAN Network Identifier，用来区分不同的镜像流量，取值范围1~16777215
        :type vni: int (optional)

        :param packet_length: 数据包长度，镜像的每个数据包中的字节数，取值范围0或者100~1500，0代表镜像这个会话
        :type packet_length: int (optional)
        """
        super().__init__()
        self.traffic_mirror_session_id = traffic_mirror_session_id
        self.client_token = client_token
        self.action = action
        self.name = name
        self.description = description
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
        :rtype: UpdateTrafficImageSessionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('trafficMirrorSessionId') is not None:
            self.traffic_mirror_session_id = m.get('trafficMirrorSessionId')
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('trafficMirrorRuleGroupId') is not None:
            self.traffic_mirror_rule_group_id = m.get('trafficMirrorRuleGroupId')
        if m.get('vni') is not None:
            self.vni = m.get('vni')
        if m.get('packetLength') is not None:
            self.packet_length = m.get('packetLength')
        return self
