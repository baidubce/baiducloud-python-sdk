"""
ResourceMonthInstanceBill information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ResourceMonthInstanceBill(AbstractModel):
    """
    ResourceMonthInstanceBill
    """

    def __init__(
        self,
        vendor=None,
        account_id=None,
        service_type=None,
        service_type_name=None,
        product_type=None,
        region=None,
        instance_id=None,
        order_id=None,
        order_type=None,
        order_type_desc=None,
        order_purchase_time=None,
        start_time=None,
        end_time=None,
        configuration_ch=None,
        tag=None,
        duration=None,
        charge_item=None,
        charge_item_desc=None,
        amount=None,
        amount_unit=None,
        discount_amount=None,
        unit_price=None,
        pricing_unit=None,
        discount_unit=None,
        tex=None,
        catalog_price=None,
        promotion_price=None,
        origin_price=None,
        finance_price=None,
        cash=None,
        rebate=None,
        credit_cost=None,
        credit_refund=None,
        debt=None,
        no_paid_price=None,
        coupon_price=None,
        discount_coupon_price=None,
        discount_price=None,
        sys_gold=None,
        sku_id=None,
        json_flavor=None,
        product_category=None,
    ):
        """
        Initialize ResourceMonthInstanceBill instance.

        :param vendor: 供应商名称，默认为百度智能云
        :type vendor: str (optional)

        :param account_id: 账单所属账户的ID
        :type account_id: str (optional)

        :param service_type: 产品名
        :type service_type: str (optional)

        :param service_type_name: 产品中文名
        :type service_type_name: str (optional)

        :param product_type: 计费类型：prepay/postpay，分别表示预付费/后付费
        :type product_type: str (optional)

        :param region: 区域
        :type region: str (optional)

        :param instance_id: 资源ID
        :type instance_id: str (optional)

        :param order_id: 预付费字段，资源购买的订单id
        :type order_id: str (optional)

        :param order_type: 预付费字段，订单类型
        :type order_type: str (optional)

        :param order_type_desc: 预付费字段，订单类型（中文）
        :type order_type_desc: str (optional)

        :param order_purchase_time: 预付费字段，订单的支付时间，utc时间
        :type order_purchase_time: str (optional)

        :param start_time: 订单创建时间（预付费）/资源账单开始时间（后付费），utc时间
        :type start_time: str (optional)

        :param end_time: 资源账单结束时间（后付费），utc时间
        :type end_time: str (optional)

        :param configuration_ch: 产品中文配置
        :type configuration_ch: str (optional)

        :param tag: 资源tag信息
        :type tag: str (optional)

        :param duration: 预付费服务时长
        :type duration: str (optional)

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

        :param discount_unit: 折扣率，若存在多个折扣，以\"/\"分隔
        :type discount_unit: str (optional)

        :param tex: 税率
        :type tex: decimal.Decimal (optional)

        :param catalog_price: 原价
        :type catalog_price: decimal.Decimal (optional)

        :param promotion_price: 价格优惠
        :type promotion_price: decimal.Decimal (optional)

        :param origin_price: 账单金额
        :type origin_price: decimal.Decimal (optional)

        :param finance_price: 应付金额
        :type finance_price: decimal.Decimal (optional)

        :param cash: 现金支付金额
        :type cash: decimal.Decimal (optional)

        :param rebate: 返点支付金额
        :type rebate: decimal.Decimal (optional)

        :param credit_cost: 账期未还金额
        :type credit_cost: decimal.Decimal (optional)

        :param credit_refund: 账期退款金额
        :type credit_refund: decimal.Decimal (optional)

        :param debt: 欠款金额
        :type debt: decimal.Decimal (optional)

        :param no_paid_price: 优惠金额
        :type no_paid_price: decimal.Decimal (optional)

        :param coupon_price: 代金券金额
        :type coupon_price: decimal.Decimal (optional)

        :param discount_coupon_price: 折扣券金额
        :type discount_coupon_price: decimal.Decimal (optional)

        :param discount_price: 折扣金额
        :type discount_price: decimal.Decimal (optional)

        :param sys_gold: 销账金额
        :type sys_gold: decimal.Decimal (optional)

        :param sku_id: 云商品编号
        :type sku_id: str (optional)

        :param json_flavor: json_flavor attribute
        :type json_flavor: str (optional)

        :param product_category: 资源类型，例如bcc_gpu/bcc_ebc，默认为serviceType字段。
        :type product_category: str (optional)
        """
        super().__init__()
        self.vendor = vendor
        self.account_id = account_id
        self.service_type = service_type
        self.service_type_name = service_type_name
        self.product_type = product_type
        self.region = region
        self.instance_id = instance_id
        self.order_id = order_id
        self.order_type = order_type
        self.order_type_desc = order_type_desc
        self.order_purchase_time = order_purchase_time
        self.start_time = start_time
        self.end_time = end_time
        self.configuration_ch = configuration_ch
        self.tag = tag
        self.duration = duration
        self.charge_item = charge_item
        self.charge_item_desc = charge_item_desc
        self.amount = amount
        self.amount_unit = amount_unit
        self.discount_amount = discount_amount
        self.unit_price = unit_price
        self.pricing_unit = pricing_unit
        self.discount_unit = discount_unit
        self.tex = tex
        self.catalog_price = catalog_price
        self.promotion_price = promotion_price
        self.origin_price = origin_price
        self.finance_price = finance_price
        self.cash = cash
        self.rebate = rebate
        self.credit_cost = credit_cost
        self.credit_refund = credit_refund
        self.debt = debt
        self.no_paid_price = no_paid_price
        self.coupon_price = coupon_price
        self.discount_coupon_price = discount_coupon_price
        self.discount_price = discount_price
        self.sys_gold = sys_gold
        self.sku_id = sku_id
        self.json_flavor = json_flavor
        self.product_category = product_category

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
        if self.account_id is not None:
            result['accountId'] = self.account_id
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
        if self.order_id is not None:
            result['orderId'] = self.order_id
        if self.order_type is not None:
            result['orderType'] = self.order_type
        if self.order_type_desc is not None:
            result['orderTypeDesc'] = self.order_type_desc
        if self.order_purchase_time is not None:
            result['orderPurchaseTime'] = self.order_purchase_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.configuration_ch is not None:
            result['configurationCH'] = self.configuration_ch
        if self.tag is not None:
            result['tag'] = self.tag
        if self.duration is not None:
            result['duration'] = self.duration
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
        if self.discount_unit is not None:
            result['discountUnit'] = self.discount_unit
        if self.tex is not None:
            result['tex'] = self.tex
        if self.catalog_price is not None:
            result['catalogPrice'] = self.catalog_price
        if self.promotion_price is not None:
            result['promotionPrice'] = self.promotion_price
        if self.origin_price is not None:
            result['originPrice'] = self.origin_price
        if self.finance_price is not None:
            result['financePrice'] = self.finance_price
        if self.cash is not None:
            result['cash'] = self.cash
        if self.rebate is not None:
            result['rebate'] = self.rebate
        if self.credit_cost is not None:
            result['creditCost'] = self.credit_cost
        if self.credit_refund is not None:
            result['creditRefund'] = self.credit_refund
        if self.debt is not None:
            result['debt'] = self.debt
        if self.no_paid_price is not None:
            result['noPaidPrice'] = self.no_paid_price
        if self.coupon_price is not None:
            result['couponPrice'] = self.coupon_price
        if self.discount_coupon_price is not None:
            result['discountCouponPrice'] = self.discount_coupon_price
        if self.discount_price is not None:
            result['discountPrice'] = self.discount_price
        if self.sys_gold is not None:
            result['sysGold'] = self.sys_gold
        if self.sku_id is not None:
            result['skuId'] = self.sku_id
        if self.json_flavor is not None:
            result['jsonFlavor'] = self.json_flavor
        if self.product_category is not None:
            result['productCategory'] = self.product_category
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ResourceMonthInstanceBill

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('vendor') is not None:
            self.vendor = m.get('vendor')
        if m.get('accountId') is not None:
            self.account_id = m.get('accountId')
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
        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')
        if m.get('orderType') is not None:
            self.order_type = m.get('orderType')
        if m.get('orderTypeDesc') is not None:
            self.order_type_desc = m.get('orderTypeDesc')
        if m.get('orderPurchaseTime') is not None:
            self.order_purchase_time = m.get('orderPurchaseTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('configurationCH') is not None:
            self.configuration_ch = m.get('configurationCH')
        if m.get('tag') is not None:
            self.tag = m.get('tag')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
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
        if m.get('discountUnit') is not None:
            self.discount_unit = m.get('discountUnit')
        if m.get('tex') is not None:
            self.tex = m.get('tex')
        if m.get('catalogPrice') is not None:
            self.catalog_price = m.get('catalogPrice')
        if m.get('promotionPrice') is not None:
            self.promotion_price = m.get('promotionPrice')
        if m.get('originPrice') is not None:
            self.origin_price = m.get('originPrice')
        if m.get('financePrice') is not None:
            self.finance_price = m.get('financePrice')
        if m.get('cash') is not None:
            self.cash = m.get('cash')
        if m.get('rebate') is not None:
            self.rebate = m.get('rebate')
        if m.get('creditCost') is not None:
            self.credit_cost = m.get('creditCost')
        if m.get('creditRefund') is not None:
            self.credit_refund = m.get('creditRefund')
        if m.get('debt') is not None:
            self.debt = m.get('debt')
        if m.get('noPaidPrice') is not None:
            self.no_paid_price = m.get('noPaidPrice')
        if m.get('couponPrice') is not None:
            self.coupon_price = m.get('couponPrice')
        if m.get('discountCouponPrice') is not None:
            self.discount_coupon_price = m.get('discountCouponPrice')
        if m.get('discountPrice') is not None:
            self.discount_price = m.get('discountPrice')
        if m.get('sysGold') is not None:
            self.sys_gold = m.get('sysGold')
        if m.get('skuId') is not None:
            self.sku_id = m.get('skuId')
        if m.get('jsonFlavor') is not None:
            self.json_flavor = m.get('jsonFlavor')
        if m.get('productCategory') is not None:
            self.product_category = m.get('productCategory')
        return self
