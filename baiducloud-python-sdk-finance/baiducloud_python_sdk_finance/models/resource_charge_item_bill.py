"""
ResourceChargeItemBill information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ResourceChargeItemBill(AbstractModel):
    """
    ResourceChargeItemBill
    """

    def __init__(
        self,
        vendor=None,
        service_type=None,
        service_type_name=None,
        product_type=None,
        region=None,
        instance_id=None,
        short_id=None,
        start_time=None,
        end_time=None,
        configuration_ch=None,
        charge_item=None,
        charge_item_desc=None,
        amount=None,
        amount_unit=None,
        discount_amount=None,
        unit_price=None,
        pricing_unit=None,
        catalog_price=None,
        promotion_price=None,
        origin_price=None,
        finance_price=None,
        coupon_price=None,
        discount_coupon_price=None,
        discount_price=None,
        cash_equivalent_coupon_price=None,
        sys_gold=None,
    ):
        """
        Initialize ResourceChargeItemBill instance.

        :param vendor: 供应商名称，默认为百度智能云
        :type vendor: str (optional)

        :param service_type: 产品名
        :type service_type: str (optional)

        :param service_type_name: 产品中文名
        :type service_type_name: str (optional)

        :param product_type: 计费类型：prepay/postpay，分别表示预付费/后付费，目前只有后付费
        :type product_type: str (optional)

        :param region: 区域
        :type region: str (optional)

        :param instance_id: 资源长ID
        :type instance_id: str (optional)

        :param short_id: 资源短ID
        :type short_id: str (optional)

        :param start_time: 计费项账单开始时间（后付费），utc时间
        :type start_time: str (optional)

        :param end_time: 计费项账单结束时间（后付费），utc时间
        :type end_time: str (optional)

        :param configuration_ch: 产品中文配置
        :type configuration_ch: str (optional)

        :param charge_item: 后付费计费项英文名
        :type charge_item: str (optional)

        :param charge_item_desc: 后付费计费项中文名
        :type charge_item_desc: str (optional)

        :param amount: 用量
        :type amount: str (optional)

        :param amount_unit: 用量单位
        :type amount_unit: str (optional)

        :param discount_amount: 折扣用量
        :type discount_amount: str (optional)

        :param unit_price: 产品单价
        :type unit_price: str (optional)

        :param pricing_unit: 价格单位
        :type pricing_unit: str (optional)

        :param catalog_price: 原价
        :type catalog_price: decimal.Decimal (optional)

        :param promotion_price: 价格优惠
        :type promotion_price: decimal.Decimal (optional)

        :param origin_price: 账单金额
        :type origin_price: decimal.Decimal (optional)

        :param finance_price: 应付金额
        :type finance_price: decimal.Decimal (optional)

        :param coupon_price: 代金券金额
        :type coupon_price: decimal.Decimal (optional)

        :param discount_coupon_price: 折扣券金额
        :type discount_coupon_price: decimal.Decimal (optional)

        :param discount_price: 折扣金额
        :type discount_price: decimal.Decimal (optional)

        :param cash_equivalent_coupon_price: 现金折扣券金额
        :type cash_equivalent_coupon_price: decimal.Decimal (optional)

        :param sys_gold: 销账金额
        :type sys_gold: decimal.Decimal (optional)
        """
        super().__init__()
        self.vendor = vendor
        self.service_type = service_type
        self.service_type_name = service_type_name
        self.product_type = product_type
        self.region = region
        self.instance_id = instance_id
        self.short_id = short_id
        self.start_time = start_time
        self.end_time = end_time
        self.configuration_ch = configuration_ch
        self.charge_item = charge_item
        self.charge_item_desc = charge_item_desc
        self.amount = amount
        self.amount_unit = amount_unit
        self.discount_amount = discount_amount
        self.unit_price = unit_price
        self.pricing_unit = pricing_unit
        self.catalog_price = catalog_price
        self.promotion_price = promotion_price
        self.origin_price = origin_price
        self.finance_price = finance_price
        self.coupon_price = coupon_price
        self.discount_coupon_price = discount_coupon_price
        self.discount_price = discount_price
        self.cash_equivalent_coupon_price = cash_equivalent_coupon_price
        self.sys_gold = sys_gold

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
        if self.vendor is not None:
            result['vendor'] = self.vendor
        if self.service_type is not None:
            result['serviceType'] = self.service_type
        if self.service_type_name is not None:
            result['serviceTypeName'] = self.service_type_name
        if self.product_type is not None:
            result['productType'] = self.product_type
        if self.region is not None:
            result['region'] = self.region
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.short_id is not None:
            result['shortId'] = self.short_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.configuration_ch is not None:
            result['configurationCH'] = self.configuration_ch
        if self.charge_item is not None:
            result['chargeItem'] = self.charge_item
        if self.charge_item_desc is not None:
            result['chargeItemDesc'] = self.charge_item_desc
        if self.amount is not None:
            result['amount'] = self.amount
        if self.amount_unit is not None:
            result['amountUnit'] = self.amount_unit
        if self.discount_amount is not None:
            result['discountAmount'] = self.discount_amount
        if self.unit_price is not None:
            result['unitPrice'] = self.unit_price
        if self.pricing_unit is not None:
            result['pricingUnit'] = self.pricing_unit
        if self.catalog_price is not None:
            result['catalogPrice'] = self.catalog_price
        if self.promotion_price is not None:
            result['promotionPrice'] = self.promotion_price
        if self.origin_price is not None:
            result['originPrice'] = self.origin_price
        if self.finance_price is not None:
            result['financePrice'] = self.finance_price
        if self.coupon_price is not None:
            result['couponPrice'] = self.coupon_price
        if self.discount_coupon_price is not None:
            result['discountCouponPrice'] = self.discount_coupon_price
        if self.discount_price is not None:
            result['discountPrice'] = self.discount_price
        if self.cash_equivalent_coupon_price is not None:
            result['cashEquivalentCouponPrice'] = self.cash_equivalent_coupon_price
        if self.sys_gold is not None:
            result['sysGold'] = self.sys_gold
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ResourceChargeItemBill

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('vendor') is not None:
            self.vendor = m.get('vendor')
        if m.get('serviceType') is not None:
            self.service_type = m.get('serviceType')
        if m.get('serviceTypeName') is not None:
            self.service_type_name = m.get('serviceTypeName')
        if m.get('productType') is not None:
            self.product_type = m.get('productType')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('shortId') is not None:
            self.short_id = m.get('shortId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('configurationCH') is not None:
            self.configuration_ch = m.get('configurationCH')
        if m.get('chargeItem') is not None:
            self.charge_item = m.get('chargeItem')
        if m.get('chargeItemDesc') is not None:
            self.charge_item_desc = m.get('chargeItemDesc')
        if m.get('amount') is not None:
            self.amount = m.get('amount')
        if m.get('amountUnit') is not None:
            self.amount_unit = m.get('amountUnit')
        if m.get('discountAmount') is not None:
            self.discount_amount = m.get('discountAmount')
        if m.get('unitPrice') is not None:
            self.unit_price = m.get('unitPrice')
        if m.get('pricingUnit') is not None:
            self.pricing_unit = m.get('pricingUnit')
        if m.get('catalogPrice') is not None:
            self.catalog_price = m.get('catalogPrice')
        if m.get('promotionPrice') is not None:
            self.promotion_price = m.get('promotionPrice')
        if m.get('originPrice') is not None:
            self.origin_price = m.get('originPrice')
        if m.get('financePrice') is not None:
            self.finance_price = m.get('financePrice')
        if m.get('couponPrice') is not None:
            self.coupon_price = m.get('couponPrice')
        if m.get('discountCouponPrice') is not None:
            self.discount_coupon_price = m.get('discountCouponPrice')
        if m.get('discountPrice') is not None:
            self.discount_price = m.get('discountPrice')
        if m.get('cashEquivalentCouponPrice') is not None:
            self.cash_equivalent_coupon_price = m.get('cashEquivalentCouponPrice')
        if m.get('sysGold') is not None:
            self.sys_gold = m.get('sysGold')
        return self
