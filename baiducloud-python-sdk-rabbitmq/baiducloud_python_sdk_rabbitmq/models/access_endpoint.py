"""
AccessEndpoint information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AccessEndpoint(AbstractModel):
    """
    AccessEndpoint
    """

    def __init__(self, encryption_in_transit=None, endpoint=None, messaging_protocol=None, authentication_mode=None):
        """
        Initialize AccessEndpoint instance.

        :param encryption_in_transit: encryption_in_transit attribute
        :type encryption_in_transit: str (optional)

        :param endpoint: 客户端连接地址，格式为 `域名:端口`。域名尚未生成时返回空字符串，请稍后重新查询。
        :type endpoint: str (optional)

        :param messaging_protocol: 消息协议，例如 `AMQP_0_9_1`。
        :type messaging_protocol: str (optional)

        :param authentication_mode: 认证方式，例如 `SASL_PLAIN`。
        :type authentication_mode: str (optional)
        """
        super().__init__()
        self.encryption_in_transit = encryption_in_transit
        self.endpoint = endpoint
        self.messaging_protocol = messaging_protocol
        self.authentication_mode = authentication_mode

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
        if self.encryption_in_transit is not None:
            result['encryptionInTransit'] = self.encryption_in_transit
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint
        if self.messaging_protocol is not None:
            result['messagingProtocol'] = self.messaging_protocol
        if self.authentication_mode is not None:
            result['authenticationMode'] = self.authentication_mode
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AccessEndpoint

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('encryptionInTransit') is not None:
            self.encryption_in_transit = m.get('encryptionInTransit')
        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')
        if m.get('messagingProtocol') is not None:
            self.messaging_protocol = m.get('messagingProtocol')
        if m.get('authenticationMode') is not None:
            self.authentication_mode = m.get('authenticationMode')
        return self
