"""
Billing information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Billing(AbstractModel):
    """
    Billing
    """

    def __init__(
        self,
        payment=None,
        time_length=None,
        time_unit=None,
        auto_renew_enabled=None,
        auto_renew_time_length=None,
        auto_renew_time_unit=None,
        coupon_ids=None,
        is_auto_pay=None,
    ):
        """
        Initialize Billing instance.

        :param payment: 必填。付费方式，区分大小写。`Postpaid` 表示后付费，`Prepaid` 表示预付费。
        :type payment: str (optional)

        :param time_length: time_length attribute
        :type time_length: int (optional)

        :param time_unit: 购买时长单位。`payment` 为 `Prepaid` 时必填。`month` 表示月，`year` 表示年。
        :type time_unit: str (optional)

        :param auto_renew_enabled: 可选。是否开启自动续费，仅预付费生效，默认值为 `false`。
        :type auto_renew_enabled: bool (optional)

        :param auto_renew_time_length: auto_renew_time_length attribute
        :type auto_renew_time_length: int (optional)

        :param auto_renew_time_unit: auto_renew_time_unit attribute
        :type auto_renew_time_unit: str (optional)

        :param coupon_ids: 可选。本次购买使用的代金券 ID 列表。
        :type coupon_ids: List[str] (optional)

        :param is_auto_pay: 可选。是否自动支付本次预付费订单，默认值为 `false`。
        :type is_auto_pay: bool (optional)
        """
        super().__init__()
        self.payment = payment
        self.time_length = time_length
        self.time_unit = time_unit
        self.auto_renew_enabled = auto_renew_enabled
        self.auto_renew_time_length = auto_renew_time_length
        self.auto_renew_time_unit = auto_renew_time_unit
        self.coupon_ids = coupon_ids
        self.is_auto_pay = is_auto_pay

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
        if self.auto_renew_enabled is not None:
            result['autoRenewEnabled'] = self.auto_renew_enabled
        if self.auto_renew_time_length is not None:
            result['autoRenewTimeLength'] = self.auto_renew_time_length
        if self.auto_renew_time_unit is not None:
            result['autoRenewTimeUnit'] = self.auto_renew_time_unit
        if self.coupon_ids is not None:
            result['couponIds'] = self.coupon_ids
        if self.is_auto_pay is not None:
            result['isAutoPay'] = self.is_auto_pay
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Billing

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
        if m.get('autoRenewEnabled') is not None:
            self.auto_renew_enabled = m.get('autoRenewEnabled')
        if m.get('autoRenewTimeLength') is not None:
            self.auto_renew_time_length = m.get('autoRenewTimeLength')
        if m.get('autoRenewTimeUnit') is not None:
            self.auto_renew_time_unit = m.get('autoRenewTimeUnit')
        if m.get('couponIds') is not None:
            self.coupon_ids = m.get('couponIds')
        if m.get('isAutoPay') is not None:
            self.is_auto_pay = m.get('isAutoPay')
        return self
