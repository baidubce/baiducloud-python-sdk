"""
Dict information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Dict(AbstractModel):
    """
    Dict
    """

    def __init__(self, entry_host=None, entry_port=None, vnet_ip=None, inet_ip=None, eip_status=None):
        """
        Initialize Dict instance.

        :param entry_host: 主机
        :type entry_host: str (optional)

        :param entry_port: 端口
        :type entry_port: int (optional)

        :param vnet_ip: 内网IP
        :type vnet_ip: str (optional)

        :param inet_ip: 公网IP
        :type inet_ip: str (optional)

        :param eip_status: 公网状态。closed：关闭、online：开通
        :type eip_status: str (optional)
        """
        super().__init__()
        self.entry_host = entry_host
        self.entry_port = entry_port
        self.vnet_ip = vnet_ip
        self.inet_ip = inet_ip
        self.eip_status = eip_status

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
        if self.entry_host is not None:
            result['entryHost'] = self.entry_host
        if self.entry_port is not None:
            result['entryPort'] = self.entry_port
        if self.vnet_ip is not None:
            result['vnetIp'] = self.vnet_ip
        if self.inet_ip is not None:
            result['inetIp'] = self.inet_ip
        if self.eip_status is not None:
            result['eipStatus'] = self.eip_status
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Dict

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('entryHost') is not None:
            self.entry_host = m.get('entryHost')
        if m.get('entryPort') is not None:
            self.entry_port = m.get('entryPort')
        if m.get('vnetIp') is not None:
            self.vnet_ip = m.get('vnetIp')
        if m.get('inetIp') is not None:
            self.inet_ip = m.get('inetIp')
        if m.get('eipStatus') is not None:
            self.eip_status = m.get('eipStatus')
        return self
