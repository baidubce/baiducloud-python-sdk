"""
PortConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PortConf(AbstractModel):
    """
    PortConf
    """

    def __init__(
        self, name=None, port=None, protocol=None, prefix=None, rewrite=None, access_port=None, access_mode=None
    ):
        """
        Initialize PortConf instance.

        :param name: name attribute
        :type name: str (optional)

        :param port: 必填。端口号
        :type port: int (optional)

        :param protocol: 选填。协议，可选http、tcp、udp，默认http。非http端口不生成网关路由
        :type protocol: str (optional)

        :param prefix: 选填。网关路由前缀，默认按服务和端口自动生成
        :type prefix: str (optional)

        :param rewrite: 选填。网关路由重写路径，默认为/
        :type rewrite: str (optional)

        :param access_port: access_port attribute
        :type access_port: int (optional)

        :param access_mode: access_mode attribute
        :type access_mode: str (optional)
        """
        super().__init__()
        self.name = name
        self.port = port
        self.protocol = protocol
        self.prefix = prefix
        self.rewrite = rewrite
        self.access_port = access_port
        self.access_mode = access_mode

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
        if self.name is not None:
            result['name'] = self.name
        if self.port is not None:
            result['port'] = self.port
        if self.protocol is not None:
            result['protocol'] = self.protocol
        if self.prefix is not None:
            result['prefix'] = self.prefix
        if self.rewrite is not None:
            result['rewrite'] = self.rewrite
        if self.access_port is not None:
            result['accessPort'] = self.access_port
        if self.access_mode is not None:
            result['accessMode'] = self.access_mode
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PortConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('port') is not None:
            self.port = m.get('port')
        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')
        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')
        if m.get('rewrite') is not None:
            self.rewrite = m.get('rewrite')
        if m.get('accessPort') is not None:
            self.access_port = m.get('accessPort')
        if m.get('accessMode') is not None:
            self.access_mode = m.get('accessMode')
        return self
