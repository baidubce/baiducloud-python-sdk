"""
WebDomainConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class WebDomainConf(AbstractModel):
    """
    WebDomainConf
    """

    def __init__(self, external=None, internal=None):
        """
        Initialize WebDomainConf instance.

        :param external: 公网域名
        :type external: str (optional)

        :param internal: 内网域名
        :type internal: str (optional)
        """
        super().__init__()
        self.external = external
        self.internal = internal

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
        if self.external is not None:
            result['external'] = self.external
        if self.internal is not None:
            result['internal'] = self.internal
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: WebDomainConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('external') is not None:
            self.external = m.get('external')
        if m.get('internal') is not None:
            self.internal = m.get('internal')
        return self
