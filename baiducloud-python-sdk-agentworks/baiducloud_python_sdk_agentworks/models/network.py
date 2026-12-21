"""
Network information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_agentworks.models.cross_vpc import CrossVPC


class Network(AbstractModel):
    """
    Network
    """

    def __init__(self, allow_internet_access=None, allow_out=None, deny_out=None, cross_vpc=None):
        """
        Initialize Network instance.

        :param allow_internet_access: 是否放行公网。省略时沿用平台默认；显式 true 且 allowOut 含域名时返回 400。
        :type allow_internet_access: bool (optional)

        :param allow_out: allow_out attribute
        :type allow_out: List[str] (optional)

        :param deny_out: deny_out attribute
        :type deny_out: List[str] (optional)

        :param cross_vpc: cross_vpc attribute
        :type cross_vpc: CrossVPC (optional)
        """
        super().__init__()
        self.allow_internet_access = allow_internet_access
        self.allow_out = allow_out
        self.deny_out = deny_out
        self.cross_vpc = cross_vpc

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
        if self.allow_internet_access is not None:
            result['allowInternetAccess'] = self.allow_internet_access
        if self.allow_out is not None:
            result['allowOut'] = self.allow_out
        if self.deny_out is not None:
            result['denyOut'] = self.deny_out
        if self.cross_vpc is not None:
            result['crossVpc'] = self.cross_vpc.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Network

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('allowInternetAccess') is not None:
            self.allow_internet_access = m.get('allowInternetAccess')
        if m.get('allowOut') is not None:
            self.allow_out = m.get('allowOut')
        if m.get('denyOut') is not None:
            self.deny_out = m.get('denyOut')
        if m.get('crossVpc') is not None:
            self.cross_vpc = CrossVPC().from_dict(m.get('crossVpc'))
        return self
