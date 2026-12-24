"""
LifecycleHandlerConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.exec_action import ExecAction

from baiducloud_python_sdk_aihc.models.http_get_action import HTTPGetAction

from baiducloud_python_sdk_aihc.models.tcp_socket_action import TCPSocketAction


class LifecycleHandlerConf(AbstractModel):
    """
    LifecycleHandlerConf
    """

    def __init__(self, aihc_exec=None, http_get=None, tcp_socket=None, sleep_sec=None):
        """
        Initialize LifecycleHandlerConf instance.

        :param aihc_exec: aihc_exec attribute
        :type aihc_exec: ExecAction (optional)

        :param http_get: http_get attribute
        :type http_get: HTTPGetAction (optional)

        :param tcp_socket: tcp_socket attribute
        :type tcp_socket: TCPSocketAction (optional)

        :param sleep_sec: 选填。等待的秒数，exec、httpGet、tcpSocket、sleepSec有且仅能有一个
        :type sleep_sec: int (optional)
        """
        super().__init__()
        self.aihc_exec = aihc_exec
        self.http_get = http_get
        self.tcp_socket = tcp_socket
        self.sleep_sec = sleep_sec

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
        if self.tcp_socket is not None:
            result['tcpSocket'] = self.tcp_socket.to_dict()
        if self.sleep_sec is not None:
            result['sleepSec'] = self.sleep_sec
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: LifecycleHandlerConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('exec') is not None:
            self.aihc_exec = ExecAction().from_dict(m.get('exec'))
        if m.get('httpGet') is not None:
            self.http_get = HTTPGetAction().from_dict(m.get('httpGet'))
        if m.get('tcpSocket') is not None:
            self.tcp_socket = TCPSocketAction().from_dict(m.get('tcpSocket'))
        if m.get('sleepSec') is not None:
            self.sleep_sec = m.get('sleepSec')
        return self
