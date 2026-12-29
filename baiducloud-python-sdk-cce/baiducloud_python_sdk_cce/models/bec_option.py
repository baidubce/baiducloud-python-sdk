"""
BECOption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class BECOption(AbstractModel):
    """
    BECOption
    """

    def __init__(self, bec_region=None, bec_city=None, bec_service_provider=None):
        """
        Initialize BECOption instance.

        :param bec_region: BEC 区域
        :type bec_region: str (optional)

        :param bec_city: BEC 城市
        :type bec_city: str (optional)

        :param bec_service_provider: BEC 运营商
        :type bec_service_provider: str (optional)
        """
        super().__init__()
        self.bec_region = bec_region
        self.bec_city = bec_city
        self.bec_service_provider = bec_service_provider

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
        if self.bec_region is not None:
            result['becRegion'] = self.bec_region
        if self.bec_city is not None:
            result['becCity'] = self.bec_city
        if self.bec_service_provider is not None:
            result['becServiceProvider'] = self.bec_service_provider
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BECOption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('becRegion') is not None:
            self.bec_region = m.get('becRegion')
        if m.get('becCity') is not None:
            self.bec_city = m.get('becCity')
        if m.get('becServiceProvider') is not None:
            self.bec_service_provider = m.get('becServiceProvider')
        return self
