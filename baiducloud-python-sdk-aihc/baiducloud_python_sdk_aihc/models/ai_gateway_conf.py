"""
AiGatewayConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AiGatewayConf(AbstractModel):
    """
    AiGatewayConf
    """

    def __init__(self, enable_auth=None, aigw_id=None, aigw_name=None, strategy=None, version=None, protocol=None):
        """
        Initialize AiGatewayConf instance.

        :param enable_auth: 必填。是否开启鉴权；本接口不更新此字段，保留原值，如需修改请到控制台「调用信息」切换Token
        :type enable_auth: bool (optional)

        :param aigw_id: 必填。实例Id
        :type aigw_id: str (optional)

        :param aigw_name: 选填。网关实例名称
        :type aigw_name: str (optional)

        :param strategy: 必填。负载均衡策略，round-robin：轮训，least-conn：最小连接数、random：随机
        :type strategy: str (optional)

        :param version: 必填。网关版本，v2：目前支持的稳定版本
        :type version: str (optional)

        :param protocol: 选填。网关协议，控制台固定传http；本接口不更新此字段，保留原值；目前不影响路由
        :type protocol: str (optional)
        """
        super().__init__()
        self.enable_auth = enable_auth
        self.aigw_id = aigw_id
        self.aigw_name = aigw_name
        self.strategy = strategy
        self.version = version
        self.protocol = protocol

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
        if self.enable_auth is not None:
            result['enableAuth'] = self.enable_auth
        if self.aigw_id is not None:
            result['aigwId'] = self.aigw_id
        if self.aigw_name is not None:
            result['aigwName'] = self.aigw_name
        if self.strategy is not None:
            result['strategy'] = self.strategy
        if self.version is not None:
            result['version'] = self.version
        if self.protocol is not None:
            result['protocol'] = self.protocol
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AiGatewayConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('enableAuth') is not None:
            self.enable_auth = m.get('enableAuth')
        if m.get('aigwId') is not None:
            self.aigw_id = m.get('aigwId')
        if m.get('aigwName') is not None:
            self.aigw_name = m.get('aigwName')
        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')
        if m.get('version') is not None:
            self.version = m.get('version')
        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')
        return self
