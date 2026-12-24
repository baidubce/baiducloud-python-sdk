"""
ProbeHandlerConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.exec_action import ExecAction

from baiducloud_python_sdk_aihc.models.http_get_action import HTTPGetAction

from baiducloud_python_sdk_aihc.models.tcp_socket_action import TCPSocketAction


class ProbeHandlerConf(AbstractModel):
    """
    ProbeHandlerConf
    """

    def __init__(self, aihc_exec=None, http_get=None, tcp_socket_action=None):
        """
        Initialize ProbeHandlerConf instance.

        :param aihc_exec: aihc_exec attribute
        :type aihc_exec: ExecAction (optional)

        :param http_get: http_get attribute
        :type http_get: HTTPGetAction (optional)

        :param tcp_socket_action: tcp_socket_action attribute
        :type tcp_socket_action: TCPSocketAction (optional)
        """
        super().__init__()
        self.aihc_exec = aihc_exec
        self.http_get = http_get
        self.tcp_socket_action = tcp_socket_action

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
        if self.aihc_exec is not None:
            result['exec'] = self.aihc_exec.to_dict()
        if self.http_get is not None:
            result['httpGet'] = self.http_get.to_dict()
        if self.tcp_socket_action is not None:
            result['tcpSocketAction'] = self.tcp_socket_action.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ProbeHandlerConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('exec') is not None:
            self.aihc_exec = ExecAction().from_dict(m.get('exec'))
        if m.get('httpGet') is not None:
            self.http_get = HTTPGetAction().from_dict(m.get('httpGet'))
        if m.get('tcpSocketAction') is not None:
            self.tcp_socket_action = TCPSocketAction().from_dict(m.get('tcpSocketAction'))
        return self
