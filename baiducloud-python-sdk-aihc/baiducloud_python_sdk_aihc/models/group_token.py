"""
GroupToken information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class GroupToken(AbstractModel):
    """
    GroupToken
    """

    def __init__(self, serveless=None, serveless_id=None, internal=None, external=None):
        """
        Initialize GroupToken instance.

        :param serveless: 网关认证Token，开启鉴权后调用时放在Authorization头里，是bearer token
        :type serveless: str (optional)

        :param serveless_id: 网关的customer id
        :type serveless_id: str (optional)

        :param internal: 内网访问Token，为空时不返回
        :type internal: str (optional)

        :param external: 公网访问Token，为空时不返回
        :type external: str (optional)
        """
        super().__init__()
        self.serveless = serveless
        self.serveless_id = serveless_id
        self.internal = internal
        self.external = external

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
        if self.serveless is not None:
            result['serveless'] = self.serveless
        if self.serveless_id is not None:
            result['servelessId'] = self.serveless_id
        if self.internal is not None:
            result['internal'] = self.internal
        if self.external is not None:
            result['external'] = self.external
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GroupToken

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serveless') is not None:
            self.serveless = m.get('serveless')
        if m.get('servelessId') is not None:
            self.serveless_id = m.get('servelessId')
        if m.get('internal') is not None:
            self.internal = m.get('internal')
        if m.get('external') is not None:
            self.external = m.get('external')
        return self
