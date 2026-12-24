"""
Response model for DescribeGroupServiceAccessResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_aihc.models.access_ip_conf import AccessIPConf
from baiducloud_python_sdk_aihc.models.access_port_conf import AccessPortConf
from baiducloud_python_sdk_aihc.models.group_ai_gate_way import GroupAIGateWay
from baiducloud_python_sdk_aihc.models.domain_info_list import DomainInfoList


class DescribeGroupServiceAccessResponse(BceResponse):
    """
    DescribeGroupServiceAccessResponse
    """

    def __init__(
        self, request_id=None, enable_auth=None, access_ips=None, access_ports=None, ai_gateway=None, domains=None
    ):
        """
        Initialize DescribeGroupServiceAccessResponse response.

        :param request_id: 唯一标识请求，用于日志排查
        :type request_id: str (optional)

        :param enable_auth: 是否开启鉴权
        :type enable_auth: bool (optional)

        :param access_ips: access_ips field
        :type access_ips: AccessIPConf (optional)

        :param access_ports: 访问端口
        :type access_ports: List[AccessPortConf] (optional)

        :param ai_gateway: ai_gateway field
        :type ai_gateway: GroupAIGateWay (optional)

        :param domains: 自定义域名，key为端口号。网关没有绑定自定义域名时为null
        :type domains: Dict[str, DomainInfoList] (optional)
        """
        super().__init__()
        self.request_id = request_id
        self.enable_auth = enable_auth
        self.access_ips = access_ips
        self.access_ports = access_ports
        self.ai_gateway = ai_gateway
        self.domains = domains

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.enable_auth is not None:
            result['enableAuth'] = self.enable_auth
        if self.access_ips is not None:
            result['accessIPs'] = self.access_ips.to_dict()
        if self.access_ports is not None:
            result['accessPorts'] = [i.to_dict() for i in self.access_ports]
        if self.ai_gateway is not None:
            result['aiGateway'] = self.ai_gateway.to_dict()
        if self.domains is not None:
            result['domains'] = {k: v.to_dict() for k, v in self.domains.items()}
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeGroupServiceAccessResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('enableAuth') is not None:
            self.enable_auth = m.get('enableAuth')
        if m.get('accessIPs') is not None:
            self.access_ips = AccessIPConf().from_dict(m.get('accessIPs'))
        if m.get('accessPorts') is not None:
            self.access_ports = [AccessPortConf().from_dict(i) for i in m.get('accessPorts')]
        if m.get('aiGateway') is not None:
            self.ai_gateway = GroupAIGateWay().from_dict(m.get('aiGateway'))
        if m.get('domains') is not None:
            self.domains = {k: DomainInfoList().from_dict(v) for k, v in m.get('domains').items()}
        return self
