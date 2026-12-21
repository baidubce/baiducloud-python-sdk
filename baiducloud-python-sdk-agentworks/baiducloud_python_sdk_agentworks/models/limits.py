"""
Limits information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Limits(AbstractModel):
    """
    Limits
    """

    def __init__(self, max_lifetime=None, idle_timeout=None, max_turns=None):
        """
        Initialize Limits instance.

        :param max_lifetime: 会话总 TTL，从创建时计算。支持 30m、2h、90s 或裸秒数；声明值须落在单轮上限与会话 TTL 上限之间。
        :type max_lifetime: str (optional)

        :param idle_timeout: idle_timeout attribute
        :type idle_timeout: str (optional)

        :param max_turns: 单会话最大轮数。
        :type max_turns: int (optional)
        """
        super().__init__()
        self.max_lifetime = max_lifetime
        self.idle_timeout = idle_timeout
        self.max_turns = max_turns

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
        if self.max_lifetime is not None:
            result['maxLifetime'] = self.max_lifetime
        if self.idle_timeout is not None:
            result['idleTimeout'] = self.idle_timeout
        if self.max_turns is not None:
            result['maxTurns'] = self.max_turns
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Limits

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('maxLifetime') is not None:
            self.max_lifetime = m.get('maxLifetime')
        if m.get('idleTimeout') is not None:
            self.idle_timeout = m.get('idleTimeout')
        if m.get('maxTurns') is not None:
            self.max_turns = m.get('maxTurns')
        return self
