"""
TriggerClaimMapping information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TriggerClaimMapping(AbstractModel):
    """
    TriggerClaimMapping
    """

    def __init__(self, cfc_from=None, to=None, location=None):
        """
        Initialize TriggerClaimMapping instance.

        :param cfc_from: JWT 声明名称。
        :type cfc_from: str (optional)

        :param to: 转发的参数名称。
        :type to: str (optional)

        :param location: 目标位置，可取 header、cookie 或 form。
        :type location: str (optional)
        """
        super().__init__()
        self.cfc_from = cfc_from
        self.to = to
        self.location = location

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
        if self.cfc_from is not None:
            result['from'] = self.cfc_from
        if self.to is not None:
            result['to'] = self.to
        if self.location is not None:
            result['location'] = self.location
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TriggerClaimMapping

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('from') is not None:
            self.cfc_from = m.get('from')
        if m.get('to') is not None:
            self.to = m.get('to')
        if m.get('location') is not None:
            self.location = m.get('location')
        return self
