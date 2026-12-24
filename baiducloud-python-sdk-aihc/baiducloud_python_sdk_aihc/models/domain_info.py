"""
DomainInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DomainInfo(AbstractModel):
    """
    DomainInfo
    """

    def __init__(self, address=None, protocols=None):
        """
        Initialize DomainInfo instance.

        :param address: 域名
        :type address: str (optional)

        :param protocols: 域名支持的协议，HTTP、HTTPS
        :type protocols: List[str] (optional)
        """
        super().__init__()
        self.address = address
        self.protocols = protocols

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
        if self.address is not None:
            result['address'] = self.address
        if self.protocols is not None:
            result['protocols'] = self.protocols
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DomainInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('address') is not None:
            self.address = m.get('address')
        if m.get('protocols') is not None:
            self.protocols = m.get('protocols')
        return self
