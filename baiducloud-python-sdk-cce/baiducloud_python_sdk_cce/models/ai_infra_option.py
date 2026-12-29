"""
AIInfraOption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AIInfraOption(AbstractModel):
    """
    AIInfraOption
    """

    def __init__(
        self,
        server_less_relay_ip=None,
        server_less_relay_pw=None,
        hosts_file=None,
        template_id=None,
        cluster_name=None,
    ):
        """
        Initialize AIInfraOption instance.

        :param server_less_relay_ip: Serverless 中IP
        :type server_less_relay_ip: str (optional)

        :param server_less_relay_pw: Serverless 中密码
        :type server_less_relay_pw: str (optional)

        :param hosts_file: Hosts 文件配置
        :type hosts_file: str (optional)

        :param template_id: 模板 ID
        :type template_id: str (optional)

        :param cluster_name: Infra 集群名称
        :type cluster_name: str (optional)
        """
        super().__init__()
        self.server_less_relay_ip = server_less_relay_ip
        self.server_less_relay_pw = server_less_relay_pw
        self.hosts_file = hosts_file
        self.template_id = template_id
        self.cluster_name = cluster_name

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
        if self.server_less_relay_ip is not None:
            result['serverLessRelayIP'] = self.server_less_relay_ip
        if self.server_less_relay_pw is not None:
            result['serverLessRelayPW'] = self.server_less_relay_pw
        if self.hosts_file is not None:
            result['hostsFile'] = self.hosts_file
        if self.template_id is not None:
            result['templateID'] = self.template_id
        if self.cluster_name is not None:
            result['clusterName'] = self.cluster_name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AIInfraOption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serverLessRelayIP') is not None:
            self.server_less_relay_ip = m.get('serverLessRelayIP')
        if m.get('serverLessRelayPW') is not None:
            self.server_less_relay_pw = m.get('serverLessRelayPW')
        if m.get('hostsFile') is not None:
            self.hosts_file = m.get('hostsFile')
        if m.get('templateID') is not None:
            self.template_id = m.get('templateID')
        if m.get('clusterName') is not None:
            self.cluster_name = m.get('clusterName')
        return self
