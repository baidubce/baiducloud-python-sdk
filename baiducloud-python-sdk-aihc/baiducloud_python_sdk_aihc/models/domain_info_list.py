"""
DomainInfoList information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.domain_info import DomainInfo

from baiducloud_python_sdk_aihc.models.web_domain_conf import WebDomainConf


class DomainInfoList(AbstractModel):
    """
    DomainInfoList
    """

    def __init__(self, domains=None, web_domains=None):
        """
        Initialize DomainInfoList instance.

        :param domains: 该端口路由绑定的自定义域名
        :type domains: List[DomainInfo] (optional)

        :param web_domains: web_domains attribute
        :type web_domains: WebDomainConf (optional)
        """
        super().__init__()
        self.domains = domains
        self.web_domains = web_domains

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
        if self.domains is not None:
            result['domains'] = [i.to_dict() for i in self.domains]
        if self.web_domains is not None:
            result['webDomains'] = self.web_domains.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DomainInfoList

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('domains') is not None:
            self.domains = [DomainInfo().from_dict(i) for i in m.get('domains')]
        if m.get('webDomains') is not None:
            self.web_domains = WebDomainConf().from_dict(m.get('webDomains'))
        return self
