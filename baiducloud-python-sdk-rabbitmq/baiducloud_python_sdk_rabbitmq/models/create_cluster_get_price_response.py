"""
Request entity for CreateClusterGetPriceResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CreateClusterGetPriceResponse(BceResponse):
    """
    CreateClusterGetPriceResponse
    """

    def __init__(self, cluster_price=None):
        """
        Initialize CreateClusterGetPriceResponse response.

        :param cluster_price: 整个集群的节点和磁盘费用，不含弹性公网 IP（EIP）费用。后付费返回 1 分钟的价格，预付费返回指定购买时长的总价。
        :type cluster_price: float (optional)
        """
        super().__init__()
        self.cluster_price = cluster_price

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.cluster_price is not None:
            result['clusterPrice'] = self.cluster_price
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateClusterGetPriceResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clusterPrice') is not None:
            self.cluster_price = m.get('clusterPrice')
        return self
