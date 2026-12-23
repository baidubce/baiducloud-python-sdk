"""
SplitBill information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_finance.models.product_month_bill_item import ProductMonthBillItem


class SplitBill(AbstractModel):
    """
    SplitBill
    """

    def __init__(
        self,
        service_type=None,
        service_type_name=None,
        product_type=None,
        origin_price=None,
        promotion_price=None,
        catalog_price=None,
        finance_price=None,
        cash=None,
        rebate=None,
        credit_cost=None,
        credit_refund=None,
        credit_refund_deduct=None,
        debt=None,
        no_paid_price=None,
        coupon_price=None,
        discount_coupon_price=None,
        discount_price=None,
        cash_equivalent_coupon_price=None,
        sys_gold=None,
        unconfirm_price=None,
        deduct_price=None,
        deduct_cash=None,
        deduct_rebate=None,
        deduct_credit_cost=None,
        deduct_coupon_price=None,
        deduct_discount_coupon_price=None,
        deduct_discount_price=None,
        deduct_cash_equivalent_coupon_price=None,
        saving_plan_deduct_price=None,
        items=None,
    ):
        """
        Initialize SplitBill instance.

        :param service_type: 产品名； all 则为全部产品。
        :type service_type: str (optional)

        :param service_type_name: 产品中文名，汇总对象中表示全部产品。
        :type service_type_name: str (optional)

        :param product_type: 付费类型，汇总示例中 all 表示全部。
        :type product_type: str (optional)

        :param origin_price: 账单金额。
        :type origin_price: decimal.Decimal (optional)

        :param promotion_price: 促销优惠金额。
        :type promotion_price: decimal.Decimal (optional)

        :param catalog_price: 目录价。
        :type catalog_price: decimal.Decimal (optional)

        :param finance_price: 应付金额。
        :type finance_price: decimal.Decimal (optional)

        :param cash: 现金支付。
        :type cash: decimal.Decimal (optional)

        :param rebate: 返点支付。
        :type rebate: decimal.Decimal (optional)

        :param credit_cost: 账期未还。
        :type credit_cost: decimal.Decimal (optional)

        :param credit_refund: 账期退款。
        :type credit_refund: decimal.Decimal (optional)

        :param credit_refund_deduct: 账期退款抵扣。
        :type credit_refund_deduct: decimal.Decimal (optional)

        :param debt: 欠费金额。
        :type debt: decimal.Decimal (optional)

        :param no_paid_price: 优惠金额。
        :type no_paid_price: decimal.Decimal (optional)

        :param coupon_price: 代金券支付。
        :type coupon_price: decimal.Decimal (optional)

        :param discount_coupon_price: 折扣券支付。
        :type discount_coupon_price: decimal.Decimal (optional)

        :param discount_price: 折扣金额。
        :type discount_price: decimal.Decimal (optional)

        :param cash_equivalent_coupon_price: 现金等额券金额。
        :type cash_equivalent_coupon_price: decimal.Decimal (optional)

        :param sys_gold: 销账金额。
        :type sys_gold: decimal.Decimal (optional)

        :param unconfirm_price: 待确认金额。
        :type unconfirm_price: decimal.Decimal (optional)

        :param deduct_price: 特殊调减总金额。
        :type deduct_price: decimal.Decimal (optional)

        :param deduct_cash: 现金调减退款。
        :type deduct_cash: decimal.Decimal (optional)

        :param deduct_rebate: 返点调减退款。
        :type deduct_rebate: decimal.Decimal (optional)

        :param deduct_credit_cost: 账期调减退款。
        :type deduct_credit_cost: decimal.Decimal (optional)

        :param deduct_coupon_price: 代金券调减。
        :type deduct_coupon_price: decimal.Decimal (optional)

        :param deduct_discount_coupon_price: 折扣券调减金额。
        :type deduct_discount_coupon_price: decimal.Decimal (optional)

        :param deduct_discount_price: 折扣调减金额。
        :type deduct_discount_price: decimal.Decimal (optional)

        :param deduct_cash_equivalent_coupon_price: 现金券调减金额。
        :type deduct_cash_equivalent_coupon_price: decimal.Decimal (optional)

        :param saving_plan_deduct_price: 节省计划抵扣金额。
        :type saving_plan_deduct_price: decimal.Decimal (optional)

        :param items: 各产品明细数组。汇总对象中为数组，明细对象中可为 null。
        :type items: List[ProductMonthBillItem] (optional)
        """
        super().__init__()
        self.service_type = service_type
        self.service_type_name = service_type_name
        self.product_type = product_type
        self.origin_price = origin_price
        self.promotion_price = promotion_price
        self.catalog_price = catalog_price
        self.finance_price = finance_price
        self.cash = cash
        self.rebate = rebate
        self.credit_cost = credit_cost
        self.credit_refund = credit_refund
        self.credit_refund_deduct = credit_refund_deduct
        self.debt = debt
        self.no_paid_price = no_paid_price
        self.coupon_price = coupon_price
        self.discount_coupon_price = discount_coupon_price
        self.discount_price = discount_price
        self.cash_equivalent_coupon_price = cash_equivalent_coupon_price
        self.sys_gold = sys_gold
        self.unconfirm_price = unconfirm_price
        self.deduct_price = deduct_price
        self.deduct_cash = deduct_cash
        self.deduct_rebate = deduct_rebate
        self.deduct_credit_cost = deduct_credit_cost
        self.deduct_coupon_price = deduct_coupon_price
        self.deduct_discount_coupon_price = deduct_discount_coupon_price
        self.deduct_discount_price = deduct_discount_price
        self.deduct_cash_equivalent_coupon_price = deduct_cash_equivalent_coupon_price
        self.saving_plan_deduct_price = saving_plan_deduct_price
        self.items = items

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
        if self.service_type is not None:
            result['serviceType'] = self.service_type
        if self.service_type_name is not None:
            result['serviceTypeName'] = self.service_type_name
        if self.product_type is not None:
            result['productType'] = self.product_type
        if self.origin_price is not None:
            result['originPrice'] = self.origin_price
        if self.promotion_price is not None:
            result['promotionPrice'] = self.promotion_price
        if self.catalog_price is not None:
            result['catalogPrice'] = self.catalog_price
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
        if self.credit_refund_deduct is not None:
            result['creditRefundDeduct'] = self.credit_refund_deduct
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
        if self.cash_equivalent_coupon_price is not None:
            result['cashEquivalentCouponPrice'] = self.cash_equivalent_coupon_price
        if self.sys_gold is not None:
            result['sysGold'] = self.sys_gold
        if self.unconfirm_price is not None:
            result['unconfirmPrice'] = self.unconfirm_price
        if self.deduct_price is not None:
            result['deductPrice'] = self.deduct_price
        if self.deduct_cash is not None:
            result['deductCash'] = self.deduct_cash
        if self.deduct_rebate is not None:
            result['deductRebate'] = self.deduct_rebate
        if self.deduct_credit_cost is not None:
            result['deductCreditCost'] = self.deduct_credit_cost
        if self.deduct_coupon_price is not None:
            result['deductCouponPrice'] = self.deduct_coupon_price
        if self.deduct_discount_coupon_price is not None:
            result['deductDiscountCouponPrice'] = self.deduct_discount_coupon_price
        if self.deduct_discount_price is not None:
            result['deductDiscountPrice'] = self.deduct_discount_price
        if self.deduct_cash_equivalent_coupon_price is not None:
            result['deductCashEquivalentCouponPrice'] = self.deduct_cash_equivalent_coupon_price
        if self.saving_plan_deduct_price is not None:
            result['savingPlanDeductPrice'] = self.saving_plan_deduct_price
        if self.items is not None:
            result['items'] = [i.to_dict() for i in self.items]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SplitBill

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceType') is not None:
            self.service_type = m.get('serviceType')
        if m.get('serviceTypeName') is not None:
            self.service_type_name = m.get('serviceTypeName')
        if m.get('productType') is not None:
            self.product_type = m.get('productType')
        if m.get('originPrice') is not None:
            self.origin_price = m.get('originPrice')
        if m.get('promotionPrice') is not None:
            self.promotion_price = m.get('promotionPrice')
        if m.get('catalogPrice') is not None:
            self.catalog_price = m.get('catalogPrice')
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
        if m.get('creditRefundDeduct') is not None:
            self.credit_refund_deduct = m.get('creditRefundDeduct')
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
        if m.get('cashEquivalentCouponPrice') is not None:
            self.cash_equivalent_coupon_price = m.get('cashEquivalentCouponPrice')
        if m.get('sysGold') is not None:
            self.sys_gold = m.get('sysGold')
        if m.get('unconfirmPrice') is not None:
            self.unconfirm_price = m.get('unconfirmPrice')
        if m.get('deductPrice') is not None:
            self.deduct_price = m.get('deductPrice')
        if m.get('deductCash') is not None:
            self.deduct_cash = m.get('deductCash')
        if m.get('deductRebate') is not None:
            self.deduct_rebate = m.get('deductRebate')
        if m.get('deductCreditCost') is not None:
            self.deduct_credit_cost = m.get('deductCreditCost')
        if m.get('deductCouponPrice') is not None:
            self.deduct_coupon_price = m.get('deductCouponPrice')
        if m.get('deductDiscountCouponPrice') is not None:
            self.deduct_discount_coupon_price = m.get('deductDiscountCouponPrice')
        if m.get('deductDiscountPrice') is not None:
            self.deduct_discount_price = m.get('deductDiscountPrice')
        if m.get('deductCashEquivalentCouponPrice') is not None:
            self.deduct_cash_equivalent_coupon_price = m.get('deductCashEquivalentCouponPrice')
        if m.get('savingPlanDeductPrice') is not None:
            self.saving_plan_deduct_price = m.get('savingPlanDeductPrice')
        if m.get('items') is not None:
            self.items = [ProductMonthBillItem().from_dict(i) for i in m.get('items')]
        return self
