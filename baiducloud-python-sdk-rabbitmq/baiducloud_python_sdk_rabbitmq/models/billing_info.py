"""
BillingInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class BillingInfo(AbstractModel):
    """
    BillingInfo
    """

    def __init__(
        self,
        payment=None,
        time_length=None,
        time_unit=None,
        expire_time=None,
        auto_renew_enabled=None,
        auto_renew_time_length=None,
        auto_renew_time_unit=None,
    ):
        """
        Initialize BillingInfo instance.

        :param payment: 付费方式，`Postpaid` 表示后付费，`Prepaid` 表示预付费。
        :type payment: str (optional)

        :param time_length: 预付费购买时长。后付费订单可返回 `0`，无对应订单信息时省略。
        :type time_length: int (optional)

        :param time_unit: time_unit attribute
        :type time_unit: str (optional)

        :param expire_time: 集群到期时间，使用 UTC 时间。没有到期时间时省略。
        :type expire_time: str (optional)

        :param auto_renew_enabled: 是否启用自动续费。仅在运行中的预付费集群有续费信息时返回。
        :type auto_renew_enabled: bool (optional)

        :param auto_renew_time_length: 每次自动续费的时长，未设置时省略。
        :type auto_renew_time_length: int (optional)

        :param auto_renew_time_unit: 自动续费时长的单位，取值为 `MONTH` 或 `YEAR`，未设置时省略。
        :type auto_renew_time_unit: str (optional)
        """
        super().__init__()
        self.payment = payment
        self.time_length = time_length
        self.time_unit = time_unit
        self.expire_time = expire_time
        self.auto_renew_enabled = auto_renew_enabled
        self.auto_renew_time_length = auto_renew_time_length
        self.auto_renew_time_unit = auto_renew_time_unit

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
        if self.payment is not None:
            result['payment'] = self.payment
        if self.time_length is not None:
            result['timeLength'] = self.time_length
        if self.time_unit is not None:
            result['timeUnit'] = self.time_unit
        if self.expire_time is not None:
            result['expireTime'] = self.expire_time
        if self.auto_renew_enabled is not None:
            result['autoRenewEnabled'] = self.auto_renew_enabled
        if self.auto_renew_time_length is not None:
            result['autoRenewTimeLength'] = self.auto_renew_time_length
        if self.auto_renew_time_unit is not None:
            result['autoRenewTimeUnit'] = self.auto_renew_time_unit
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BillingInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('payment') is not None:
            self.payment = m.get('payment')
        if m.get('timeLength') is not None:
            self.time_length = m.get('timeLength')
        if m.get('timeUnit') is not None:
            self.time_unit = m.get('timeUnit')
        if m.get('expireTime') is not None:
            self.expire_time = m.get('expireTime')
        if m.get('autoRenewEnabled') is not None:
            self.auto_renew_enabled = m.get('autoRenewEnabled')
        if m.get('autoRenewTimeLength') is not None:
            self.auto_renew_time_length = m.get('autoRenewTimeLength')
        if m.get('autoRenewTimeUnit') is not None:
            self.auto_renew_time_unit = m.get('autoRenewTimeUnit')
        return self
