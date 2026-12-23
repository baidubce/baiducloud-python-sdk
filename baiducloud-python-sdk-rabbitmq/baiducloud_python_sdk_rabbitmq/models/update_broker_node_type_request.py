"""
Request entity for UpdateBrokerNodeTypeRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateBrokerNodeTypeRequest(AbstractModel):
    """
    Request entity for UpdateBrokerNodeTypeRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, cluster_id, node_type, coupon_ids=None, is_auto_pay=None):
        """
        Initialize UpdateBrokerNodeTypeRequest request entity.

        :param cluster_id: cluster_id parameter
        :type cluster_id: str (required)

        :param node_type: node_type parameter
        :type node_type: str (required)

        :param coupon_ids: 本次变更使用的代金券 ID 列表。不使用代金券时可省略。
        :type coupon_ids: List[str] (optional)

        :param is_auto_pay: 是否自动支付本次预付费变更订单，默认值为 `false`。如有待支付金额且未开启自动支付，请及时完成支付。
        :type is_auto_pay: bool (optional)
        """
        super().__init__()
        self.cluster_id = cluster_id
        self.node_type = node_type
        self.coupon_ids = coupon_ids
        self.is_auto_pay = is_auto_pay

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.node_type is not None:
            result['nodeType'] = self.node_type
        if self.coupon_ids is not None:
            result['couponIds'] = self.coupon_ids
        if self.is_auto_pay is not None:
            result['isAutoPay'] = self.is_auto_pay
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateBrokerNodeTypeRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterId') is not None:
            self.cluster_id = m.get('clusterId')
        if m.get('nodeType') is not None:
            self.node_type = m.get('nodeType')
        if m.get('couponIds') is not None:
            self.coupon_ids = m.get('couponIds')
        if m.get('isAutoPay') is not None:
            self.is_auto_pay = m.get('isAutoPay')
        return self
