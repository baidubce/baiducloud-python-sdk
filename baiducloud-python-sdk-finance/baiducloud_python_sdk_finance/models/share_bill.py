"""
ShareBill information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ShareBill(AbstractModel):
    """
    ShareBill
    """

    def __init__(
        self,
        bill_month=None,
        bill_day=None,
        product_type=None,
        product_type_name=None,
        service_type=None,
        service_type_name=None,
        instance_id=None,
        short_id=None,
        instance_name=None,
        configuration_ch=None,
        charge_item=None,
        charge_item_desc=None,
        tag=None,
        region=None,
        region_name=None,
        order_id=None,
        order_type=None,
        order_type_desc=None,
        create_time=None,
        service_start_time=None,
        service_end_time=None,
        service_time_span=None,
        capacity=None,
        price=None,
        finance_price=None,
        catalog_price=None,
        coupon_price=None,
        discount_coupon_price=None,
        cash_equivalent_coupon_price=None,
        discount_price=None,
        sys_gold_price=None,
        share_price=None,
        share_finance_price=None,
        share_catalog_price=None,
        share_promotion_price=None,
        share_coupon_price=None,
        share_discount_coupon_price=None,
        share_cash_equivalent_coupon_price=None,
        share_discount_price=None,
        share_sys_gold_price=None,
        share_amount=None,
        deduct_package_finance_price=None,
        amount_unit=None,
        share_days=None,
        deduct_share_finance_price=None,
        deduct_share_coupon_price=None,
        deduct_share_discount_coupon_price=None,
        deduct_share_cash_equivalent_coupon_price=None,
        deduct_share_discount_price=None,
        controversial_item=None,
        op_time=None,
        confirm_time=None,
        sku_id=None,
        json_flavor=None,
        product_category=None,
    ):
        """
        Initialize ShareBill instance.

        :param bill_month: 按月查询时所属月份，格式yyyy-MM，例：2020-05。
        :type bill_month: str (optional)

        :param bill_day: 按天查询时所属天，按月查询时此项无，例：2020-05-03。
        :type bill_day: str (optional)

        :param product_type: 计费类型：prepay/postpay，分别预付费/后付费。
        :type product_type: str (optional)

        :param product_type_name: 预付费/后付费。
        :type product_type_name: str (optional)

        :param service_type: 产品英文名称，例：BCC，BOS等。
        :type service_type: str (optional)

        :param service_type_name: 产品中文名。
        :type service_type_name: str (optional)

        :param instance_id: 资源ID。
        :type instance_id: str (optional)

        :param short_id: 资源短ID。
        :type short_id: str (optional)

        :param instance_name: 资源管理中的资源名称。
        :type instance_name: str (optional)

        :param configuration_ch: 产品中文配置（后付费部分也有）。
        :type configuration_ch: str (optional)

        :param charge_item: 计费项英文名（仅后付费有，预付费没有）。
        :type charge_item: str (optional)

        :param charge_item_desc: 计费项中文名字（仅后付费有，预付费没有）。
        :type charge_item_desc: str (optional)

        :param tag: 资源tag信息。
        :type tag: str (optional)

        :param region: 区域。
        :type region: str (optional)

        :param region_name: 区域中文名称。
        :type region_name: str (optional)

        :param order_id: 订单ID。
        :type order_id: str (optional)

        :param order_type: 订单类型。
        :type order_type: str (optional)

        :param order_type_desc: 订单类型中文名称。
        :type order_type_desc: str (optional)

        :param create_time: 订单创建时间，UTC 时间。
        :type create_time: str (optional)

        :param service_start_time: 订单服务开始时间，UTC 时间。
        :type service_start_time: str (optional)

        :param service_end_time: 订单服务结束时间，UTC 时间。
        :type service_end_time: str (optional)

        :param service_time_span: 订单资源服务时长。
        :type service_time_span: str (optional)

        :param capacity: 用量包总量。
        :type capacity: str (optional)

        :param price: 账单原始金额。
        :type price: decimal.Decimal (optional)

        :param finance_price: 原始应付金额。
        :type finance_price: decimal.Decimal (optional)

        :param catalog_price: 原始目录金额。
        :type catalog_price: decimal.Decimal (optional)

        :param coupon_price: 代金券金额。
        :type coupon_price: decimal.Decimal (optional)

        :param discount_coupon_price: 折扣券金额。
        :type discount_coupon_price: decimal.Decimal (optional)

        :param cash_equivalent_coupon_price: 现金券金额。
        :type cash_equivalent_coupon_price: decimal.Decimal (optional)

        :param discount_price: 折扣金额。
        :type discount_price: decimal.Decimal (optional)

        :param sys_gold_price: 销账金额。
        :type sys_gold_price: decimal.Decimal (optional)

        :param share_price: 查询月份或当日的分摊价格。
        :type share_price: decimal.Decimal (optional)

        :param share_finance_price: 查询月份或当日的分摊应付价格。
        :type share_finance_price: decimal.Decimal (optional)

        :param share_catalog_price: 查询月份或当日的分摊目录价格。
        :type share_catalog_price: decimal.Decimal (optional)

        :param share_promotion_price: 查询月份或当日的分摊价格优惠。
        :type share_promotion_price: decimal.Decimal (optional)

        :param share_coupon_price: 查询月份或当日的分摊代金券。
        :type share_coupon_price: decimal.Decimal (optional)

        :param share_discount_coupon_price: 查询月份或当日的分摊折扣券。
        :type share_discount_coupon_price: decimal.Decimal (optional)

        :param share_cash_equivalent_coupon_price: 查询月份或当日的分摊现金券。
        :type share_cash_equivalent_coupon_price: decimal.Decimal (optional)

        :param share_discount_price: 查询月份或当日的分摊折扣金额。
        :type share_discount_price: decimal.Decimal (optional)

        :param share_sys_gold_price: 查询月份或当日的分摊销账金额。
        :type share_sys_gold_price: decimal.Decimal (optional)

        :param share_amount: 查询月份或当日的分摊用量（包括量包和所有后付费计费项）。
        :type share_amount: decimal.Decimal (optional)

        :param deduct_package_finance_price: 查询月份或当日的实例券抵扣金额。
        :type deduct_package_finance_price: decimal.Decimal (optional)

        :param amount_unit: 用量单位。
        :type amount_unit: str (optional)

        :param share_days: 查询月份或当日的分摊时长(天) （只用于CPT2、Project计费项）。
        :type share_days: int (optional)

        :param deduct_share_finance_price: 查询月份或当日的分摊特殊调减应付价格（注意：特殊调减金额为正数）。
        :type deduct_share_finance_price: decimal.Decimal (optional)

        :param deduct_share_coupon_price: 查询月份或当日的分摊特殊调减代金券（注意：特殊调减金额为正数）。
        :type deduct_share_coupon_price: decimal.Decimal (optional)

        :param deduct_share_discount_coupon_price: 查询月份或当日的分摊特殊调减折扣券（注意：特殊调减金额为正数）。
        :type deduct_share_discount_coupon_price: decimal.Decimal (optional)

        :param deduct_share_cash_equivalent_coupon_price: 查询月份或当日的分摊特殊调减现金券（注意：特殊调减金额为正数）。
        :type deduct_share_cash_equivalent_coupon_price: decimal.Decimal (optional)

        :param deduct_share_discount_price: 查询月份或当日的分摊特殊调减折扣金额（注意：特殊调减金额为正数）。
        :type deduct_share_discount_price: decimal.Decimal (optional)

        :param controversial_item: 争议标记：0 正常，1 已标记争议，2 已确认争议。仅曾标记争议的账单返回。
        :type controversial_item: int (optional)

        :param op_time: op_time attribute
        :type op_time: str (optional)

        :param confirm_time: 对争议账单进行确认的时间（仅被标记为争议账单被确认后，才会有此字段），例：2020-05-03T01:00:00Z。
        :type confirm_time: str (optional)

        :param sku_id: 云商品编号。
        :type sku_id: str (optional)

        :param json_flavor: 英文配置，按用户白名单开放。JSON 字符串反序列化后为数组，每项含 name、value、scale。
        :type json_flavor: str (optional)

        :param product_category: 资源类型，例如bcc_gpu/bcc_ebc，用户维度白名单开放，默认为serviceType字段。
        :type product_category: str (optional)
        """
        super().__init__()
        self.bill_month = bill_month
        self.bill_day = bill_day
        self.product_type = product_type
        self.product_type_name = product_type_name
        self.service_type = service_type
        self.service_type_name = service_type_name
        self.instance_id = instance_id
        self.short_id = short_id
        self.instance_name = instance_name
        self.configuration_ch = configuration_ch
        self.charge_item = charge_item
        self.charge_item_desc = charge_item_desc
        self.tag = tag
        self.region = region
        self.region_name = region_name
        self.order_id = order_id
        self.order_type = order_type
        self.order_type_desc = order_type_desc
        self.create_time = create_time
        self.service_start_time = service_start_time
        self.service_end_time = service_end_time
        self.service_time_span = service_time_span
        self.capacity = capacity
        self.price = price
        self.finance_price = finance_price
        self.catalog_price = catalog_price
        self.coupon_price = coupon_price
        self.discount_coupon_price = discount_coupon_price
        self.cash_equivalent_coupon_price = cash_equivalent_coupon_price
        self.discount_price = discount_price
        self.sys_gold_price = sys_gold_price
        self.share_price = share_price
        self.share_finance_price = share_finance_price
        self.share_catalog_price = share_catalog_price
        self.share_promotion_price = share_promotion_price
        self.share_coupon_price = share_coupon_price
        self.share_discount_coupon_price = share_discount_coupon_price
        self.share_cash_equivalent_coupon_price = share_cash_equivalent_coupon_price
        self.share_discount_price = share_discount_price
        self.share_sys_gold_price = share_sys_gold_price
        self.share_amount = share_amount
        self.deduct_package_finance_price = deduct_package_finance_price
        self.amount_unit = amount_unit
        self.share_days = share_days
        self.deduct_share_finance_price = deduct_share_finance_price
        self.deduct_share_coupon_price = deduct_share_coupon_price
        self.deduct_share_discount_coupon_price = deduct_share_discount_coupon_price
        self.deduct_share_cash_equivalent_coupon_price = deduct_share_cash_equivalent_coupon_price
        self.deduct_share_discount_price = deduct_share_discount_price
        self.controversial_item = controversial_item
        self.op_time = op_time
        self.confirm_time = confirm_time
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
        if self.bill_month is not None:
            result['billMonth'] = self.bill_month
        if self.bill_day is not None:
            result['billDay'] = self.bill_day
        if self.product_type is not None:
            result['productType'] = self.product_type
        if self.product_type_name is not None:
            result['productTypeName'] = self.product_type_name
        if self.service_type is not None:
            result['serviceType'] = self.service_type
        if self.service_type_name is not None:
            result['serviceTypeName'] = self.service_type_name
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.short_id is not None:
            result['shortId'] = self.short_id
        if self.instance_name is not None:
            result['instanceName'] = self.instance_name
        if self.configuration_ch is not None:
            result['configurationCH'] = self.configuration_ch
        if self.charge_item is not None:
            result['chargeItem'] = self.charge_item
        if self.charge_item_desc is not None:
            result['chargeItemDesc'] = self.charge_item_desc
        if self.tag is not None:
            result['tag'] = self.tag
        if self.region is not None:
            result['region'] = self.region
        if self.region_name is not None:
            result['regionName'] = self.region_name
        if self.order_id is not None:
            result['orderId'] = self.order_id
        if self.order_type is not None:
            result['orderType'] = self.order_type
        if self.order_type_desc is not None:
            result['orderTypeDesc'] = self.order_type_desc
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.service_start_time is not None:
            result['serviceStartTime'] = self.service_start_time
        if self.service_end_time is not None:
            result['serviceEndTime'] = self.service_end_time
        if self.service_time_span is not None:
            result['serviceTimeSpan'] = self.service_time_span
        if self.capacity is not None:
            result['capacity'] = self.capacity
        if self.price is not None:
            result['price'] = self.price
        if self.finance_price is not None:
            result['financePrice'] = self.finance_price
        if self.catalog_price is not None:
            result['catalogPrice'] = self.catalog_price
        if self.coupon_price is not None:
            result['couponPrice'] = self.coupon_price
        if self.discount_coupon_price is not None:
            result['discountCouponPrice'] = self.discount_coupon_price
        if self.cash_equivalent_coupon_price is not None:
            result['cashEquivalentCouponPrice'] = self.cash_equivalent_coupon_price
        if self.discount_price is not None:
            result['discountPrice'] = self.discount_price
        if self.sys_gold_price is not None:
            result['sysGoldPrice'] = self.sys_gold_price
        if self.share_price is not None:
            result['sharePrice'] = self.share_price
        if self.share_finance_price is not None:
            result['shareFinancePrice'] = self.share_finance_price
        if self.share_catalog_price is not None:
            result['shareCatalogPrice'] = self.share_catalog_price
        if self.share_promotion_price is not None:
            result['sharePromotionPrice'] = self.share_promotion_price
        if self.share_coupon_price is not None:
            result['shareCouponPrice'] = self.share_coupon_price
        if self.share_discount_coupon_price is not None:
            result['shareDiscountCouponPrice'] = self.share_discount_coupon_price
        if self.share_cash_equivalent_coupon_price is not None:
            result['shareCashEquivalentCouponPrice'] = self.share_cash_equivalent_coupon_price
        if self.share_discount_price is not None:
            result['shareDiscountPrice'] = self.share_discount_price
        if self.share_sys_gold_price is not None:
            result['shareSysGoldPrice'] = self.share_sys_gold_price
        if self.share_amount is not None:
            result['shareAmount'] = self.share_amount
        if self.deduct_package_finance_price is not None:
            result['deductPackageFinancePrice'] = self.deduct_package_finance_price
        if self.amount_unit is not None:
            result['amountUnit'] = self.amount_unit
        if self.share_days is not None:
            result['shareDays'] = self.share_days
        if self.deduct_share_finance_price is not None:
            result['deductShareFinancePrice'] = self.deduct_share_finance_price
        if self.deduct_share_coupon_price is not None:
            result['deductShareCouponPrice'] = self.deduct_share_coupon_price
        if self.deduct_share_discount_coupon_price is not None:
            result['deductShareDiscountCouponPrice'] = self.deduct_share_discount_coupon_price
        if self.deduct_share_cash_equivalent_coupon_price is not None:
            result['deductShareCashEquivalentCouponPrice'] = self.deduct_share_cash_equivalent_coupon_price
        if self.deduct_share_discount_price is not None:
            result['deductShareDiscountPrice'] = self.deduct_share_discount_price
        if self.controversial_item is not None:
            result['controversialItem'] = self.controversial_item
        if self.op_time is not None:
            result['opTime'] = self.op_time
        if self.confirm_time is not None:
            result['confirmTime'] = self.confirm_time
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
        :rtype: ShareBill

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('billMonth') is not None:
            self.bill_month = m.get('billMonth')
        if m.get('billDay') is not None:
            self.bill_day = m.get('billDay')
        if m.get('productType') is not None:
            self.product_type = m.get('productType')
        if m.get('productTypeName') is not None:
            self.product_type_name = m.get('productTypeName')
        if m.get('serviceType') is not None:
            self.service_type = m.get('serviceType')
        if m.get('serviceTypeName') is not None:
            self.service_type_name = m.get('serviceTypeName')
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('shortId') is not None:
            self.short_id = m.get('shortId')
        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')
        if m.get('configurationCH') is not None:
            self.configuration_ch = m.get('configurationCH')
        if m.get('chargeItem') is not None:
            self.charge_item = m.get('chargeItem')
        if m.get('chargeItemDesc') is not None:
            self.charge_item_desc = m.get('chargeItemDesc')
        if m.get('tag') is not None:
            self.tag = m.get('tag')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('regionName') is not None:
            self.region_name = m.get('regionName')
        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')
        if m.get('orderType') is not None:
            self.order_type = m.get('orderType')
        if m.get('orderTypeDesc') is not None:
            self.order_type_desc = m.get('orderTypeDesc')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('serviceStartTime') is not None:
            self.service_start_time = m.get('serviceStartTime')
        if m.get('serviceEndTime') is not None:
            self.service_end_time = m.get('serviceEndTime')
        if m.get('serviceTimeSpan') is not None:
            self.service_time_span = m.get('serviceTimeSpan')
        if m.get('capacity') is not None:
            self.capacity = m.get('capacity')
        if m.get('price') is not None:
            self.price = m.get('price')
        if m.get('financePrice') is not None:
            self.finance_price = m.get('financePrice')
        if m.get('catalogPrice') is not None:
            self.catalog_price = m.get('catalogPrice')
        if m.get('couponPrice') is not None:
            self.coupon_price = m.get('couponPrice')
        if m.get('discountCouponPrice') is not None:
            self.discount_coupon_price = m.get('discountCouponPrice')
        if m.get('cashEquivalentCouponPrice') is not None:
            self.cash_equivalent_coupon_price = m.get('cashEquivalentCouponPrice')
        if m.get('discountPrice') is not None:
            self.discount_price = m.get('discountPrice')
        if m.get('sysGoldPrice') is not None:
            self.sys_gold_price = m.get('sysGoldPrice')
        if m.get('sharePrice') is not None:
            self.share_price = m.get('sharePrice')
        if m.get('shareFinancePrice') is not None:
            self.share_finance_price = m.get('shareFinancePrice')
        if m.get('shareCatalogPrice') is not None:
            self.share_catalog_price = m.get('shareCatalogPrice')
        if m.get('sharePromotionPrice') is not None:
            self.share_promotion_price = m.get('sharePromotionPrice')
        if m.get('shareCouponPrice') is not None:
            self.share_coupon_price = m.get('shareCouponPrice')
        if m.get('shareDiscountCouponPrice') is not None:
            self.share_discount_coupon_price = m.get('shareDiscountCouponPrice')
        if m.get('shareCashEquivalentCouponPrice') is not None:
            self.share_cash_equivalent_coupon_price = m.get('shareCashEquivalentCouponPrice')
        if m.get('shareDiscountPrice') is not None:
            self.share_discount_price = m.get('shareDiscountPrice')
        if m.get('shareSysGoldPrice') is not None:
            self.share_sys_gold_price = m.get('shareSysGoldPrice')
        if m.get('shareAmount') is not None:
            self.share_amount = m.get('shareAmount')
        if m.get('deductPackageFinancePrice') is not None:
            self.deduct_package_finance_price = m.get('deductPackageFinancePrice')
        if m.get('amountUnit') is not None:
            self.amount_unit = m.get('amountUnit')
        if m.get('shareDays') is not None:
            self.share_days = m.get('shareDays')
        if m.get('deductShareFinancePrice') is not None:
            self.deduct_share_finance_price = m.get('deductShareFinancePrice')
        if m.get('deductShareCouponPrice') is not None:
            self.deduct_share_coupon_price = m.get('deductShareCouponPrice')
        if m.get('deductShareDiscountCouponPrice') is not None:
            self.deduct_share_discount_coupon_price = m.get('deductShareDiscountCouponPrice')
        if m.get('deductShareCashEquivalentCouponPrice') is not None:
            self.deduct_share_cash_equivalent_coupon_price = m.get('deductShareCashEquivalentCouponPrice')
        if m.get('deductShareDiscountPrice') is not None:
            self.deduct_share_discount_price = m.get('deductShareDiscountPrice')
        if m.get('controversialItem') is not None:
            self.controversial_item = m.get('controversialItem')
        if m.get('opTime') is not None:
            self.op_time = m.get('opTime')
        if m.get('confirmTime') is not None:
            self.confirm_time = m.get('confirmTime')
        if m.get('skuId') is not None:
            self.sku_id = m.get('skuId')
        if m.get('jsonFlavor') is not None:
            self.json_flavor = m.get('jsonFlavor')
        if m.get('productCategory') is not None:
            self.product_category = m.get('productCategory')
        return self
