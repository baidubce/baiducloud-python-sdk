"""
InstancePreChargingOption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InstancePreChargingOption(AbstractModel):
    """
    InstancePreChargingOption
    """

    def __init__(
        self,
        purchase_time=None,
        purchase_time_unit=None,
        auto_renew=None,
        auto_renew_time_unit=None,
        auto_renew_time=None,
    ):
        """
        Initialize InstancePreChargingOption instance.

        :param purchase_time: 购买时间
        :type purchase_time: int (optional)

        :param purchase_time_unit: 购买时间单位
        :type purchase_time_unit: str (optional)

        :param auto_renew: 是
        :type auto_renew: bool (optional)

        :param auto_renew_time_unit: 续费单位
        :type auto_renew_time_unit: str (optional)

        :param auto_renew_time: 续费时间
        :type auto_renew_time: int (optional)
        """
        super().__init__()
        self.purchase_time = purchase_time
        self.purchase_time_unit = purchase_time_unit
        self.auto_renew = auto_renew
        self.auto_renew_time_unit = auto_renew_time_unit
        self.auto_renew_time = auto_renew_time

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
        if self.purchase_time is not None:
            result['purchaseTime'] = self.purchase_time
        if self.purchase_time_unit is not None:
            result['purchaseTimeUnit'] = self.purchase_time_unit
        if self.auto_renew is not None:
            result['autoRenew'] = self.auto_renew
        if self.auto_renew_time_unit is not None:
            result['autoRenewTimeUnit'] = self.auto_renew_time_unit
        if self.auto_renew_time is not None:
            result['autoRenewTime'] = self.auto_renew_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstancePreChargingOption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('purchaseTime') is not None:
            self.purchase_time = m.get('purchaseTime')
        if m.get('purchaseTimeUnit') is not None:
            self.purchase_time_unit = m.get('purchaseTimeUnit')
        if m.get('autoRenew') is not None:
            self.auto_renew = m.get('autoRenew')
        if m.get('autoRenewTimeUnit') is not None:
            self.auto_renew_time_unit = m.get('autoRenewTimeUnit')
        if m.get('autoRenewTime') is not None:
            self.auto_renew_time = m.get('autoRenewTime')
        return self
