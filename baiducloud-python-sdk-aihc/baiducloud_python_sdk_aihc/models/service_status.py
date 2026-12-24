"""
ServiceStatus information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.access_ip_conf import AccessIPConf

from baiducloud_python_sdk_aihc.models.access_port_conf import AccessPortConf

from baiducloud_python_sdk_aihc.models.ai_gate_way import AIGateWay

from baiducloud_python_sdk_aihc.models.service_brief_stat import ServiceBriefStat


class ServiceStatus(AbstractModel):
    """
    ServiceStatus
    """

    def __init__(self, access_ips=None, access_ports=None, blb_short_id=None, ai_gateway=None, brief_stat=None):
        """
        Initialize ServiceStatus instance.

        :param access_ips: access_ips attribute
        :type access_ips: AccessIPConf (optional)

        :param access_ports: 访问端口
        :type access_ports: List[AccessPortConf] (optional)

        :param blb_short_id: BLB实例ID
        :type blb_short_id: str (optional)

        :param ai_gateway: ai_gateway attribute
        :type ai_gateway: AIGateWay (optional)

        :param brief_stat: brief_stat attribute
        :type brief_stat: ServiceBriefStat (optional)
        """
        super().__init__()
        self.access_ips = access_ips
        self.access_ports = access_ports
        self.blb_short_id = blb_short_id
        self.ai_gateway = ai_gateway
        self.brief_stat = brief_stat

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
        if self.access_ips is not None:
            result['accessIPs'] = self.access_ips.to_dict()
        if self.access_ports is not None:
            result['accessPorts'] = [i.to_dict() for i in self.access_ports]
        if self.blb_short_id is not None:
            result['blbShortId'] = self.blb_short_id
        if self.ai_gateway is not None:
            result['aiGateway'] = self.ai_gateway.to_dict()
        if self.brief_stat is not None:
            result['briefStat'] = self.brief_stat.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ServiceStatus

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('accessIPs') is not None:
            self.access_ips = AccessIPConf().from_dict(m.get('accessIPs'))
        if m.get('accessPorts') is not None:
            self.access_ports = [AccessPortConf().from_dict(i) for i in m.get('accessPorts')]
        if m.get('blbShortId') is not None:
            self.blb_short_id = m.get('blbShortId')
        if m.get('aiGateway') is not None:
            self.ai_gateway = AIGateWay().from_dict(m.get('aiGateway'))
        if m.get('briefStat') is not None:
            self.brief_stat = ServiceBriefStat().from_dict(m.get('briefStat'))
        return self
