"""
GroupAiGatewayConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GroupAiGatewayConf(AbstractModel):
    """
    GroupAiGatewayConf
    """

    def __init__(self, aigw_id=None, enable_auth=None, strategy=None, aigw_name=None, version=None, protocol=None):
        """
        Initialize GroupAiGatewayConf instance.

        :param aigw_id: 必填。AI网关实例ID，网关须处于运行中
        :type aigw_id: str (optional)

        :param enable_auth: 选填。是否开启鉴权，默认false
        :type enable_auth: bool (optional)

        :param strategy: 选填。负载均衡策略，round-robin：轮询，least-conn：最小连接数，random：随机
        :type strategy: str (optional)

        :param aigw_name: 无需填写。网关实例名称，由后端填写
        :type aigw_name: str (optional)

        :param version: 无需填写。网关版本，后端固定为v2
        :type version: str (optional)

        :param protocol: 选填。后端只保存并原样返回，目前不影响路由
        :type protocol: str (optional)
        """
        super().__init__()
        self.aigw_id = aigw_id
        self.enable_auth = enable_auth
        self.strategy = strategy
        self.aigw_name = aigw_name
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
        if self.aigw_id is not None:
            result['aigwId'] = self.aigw_id
        if self.enable_auth is not None:
            result['enableAuth'] = self.enable_auth
        if self.strategy is not None:
            result['strategy'] = self.strategy
        if self.aigw_name is not None:
            result['aigwName'] = self.aigw_name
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
        :rtype: GroupAiGatewayConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('aigwId') is not None:
            self.aigw_id = m.get('aigwId')
        if m.get('enableAuth') is not None:
            self.enable_auth = m.get('enableAuth')
        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')
        if m.get('aigwName') is not None:
            self.aigw_name = m.get('aigwName')
        if m.get('version') is not None:
            self.version = m.get('version')
        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')
        return self
