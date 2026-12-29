"""
BidOption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class BidOption(AbstractModel):
    """
    BidOption
    """

    def __init__(self, bid_mode=None, bid_price=None, bid_timeout=None, bid_release_eip=None, bid_release_cds=None):
        """
        Initialize BidOption instance.

        :param bid_mode: 竞价模式，可取值：MARKET_PRICE_BID (随市场价出价)，(用户主动出价)
        :type bid_mode: str (optional)

        :param bid_price: 竞价实例出价，bidMode=MARKET_PRICE_BID为必填项
        :type bid_price: str (optional)

        :param bid_timeout: 竞价超时（单位：分钟），当超过此时间仍未竞价成功将自动取消订单并清理实例
        :type bid_timeout: int (optional)

        :param bid_release_eip: 竞价实例被抢占释放时是否级联删除 EIP，默认为 false
        :type bid_release_eip: bool (optional)

        :param bid_release_cds: 竞价实例被抢占释放时是否级联删除 CDS，默认为 false
        :type bid_release_cds: bool (optional)
        """
        super().__init__()
        self.bid_mode = bid_mode
        self.bid_price = bid_price
        self.bid_timeout = bid_timeout
        self.bid_release_eip = bid_release_eip
        self.bid_release_cds = bid_release_cds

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
        if self.bid_mode is not None:
            result['bidMode'] = self.bid_mode
        if self.bid_price is not None:
            result['bidPrice'] = self.bid_price
        if self.bid_timeout is not None:
            result['bidTimeout'] = self.bid_timeout
        if self.bid_release_eip is not None:
            result['bidReleaseEIP'] = self.bid_release_eip
        if self.bid_release_cds is not None:
            result['bidReleaseCDS'] = self.bid_release_cds
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BidOption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('bidMode') is not None:
            self.bid_mode = m.get('bidMode')
        if m.get('bidPrice') is not None:
            self.bid_price = m.get('bidPrice')
        if m.get('bidTimeout') is not None:
            self.bid_timeout = m.get('bidTimeout')
        if m.get('bidReleaseEIP') is not None:
            self.bid_release_eip = m.get('bidReleaseEIP')
        if m.get('bidReleaseCDS') is not None:
            self.bid_release_cds = m.get('bidReleaseCDS')
        return self
