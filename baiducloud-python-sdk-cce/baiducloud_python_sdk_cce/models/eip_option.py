"""
EIPOption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EIPOption(AbstractModel):
    """
    EIPOption
    """

    def __init__(self, eip_name=None, eip_charge_type=None, eip_purchase_type=None, eip_bandwidth=None):
        """
        Initialize EIPOption instance.

        :param eip_name: EIP 名称
        :type eip_name: str (optional)

        :param eip_charge_type: EIP的计费方式，可选 [ ByTraffic, ByBandwidth ]
        :type eip_charge_type: str (optional)

        :param eip_purchase_type: eip_purchase_type attribute
        :type eip_purchase_type: str (optional)

        :param eip_bandwidth: EIP 带宽. 按带宽计费取值范围是1-200. 按流量计费取值范围是1-1000
        :type eip_bandwidth: int (optional)
        """
        super().__init__()
        self.eip_name = eip_name
        self.eip_charge_type = eip_charge_type
        self.eip_purchase_type = eip_purchase_type
        self.eip_bandwidth = eip_bandwidth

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
        if self.eip_name is not None:
            result['eipName'] = self.eip_name
        if self.eip_charge_type is not None:
            result['eipChargeType'] = self.eip_charge_type
        if self.eip_purchase_type is not None:
            result['eipPurchaseType'] = self.eip_purchase_type
        if self.eip_bandwidth is not None:
            result['eipBandwidth'] = self.eip_bandwidth
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EIPOption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('eipName') is not None:
            self.eip_name = m.get('eipName')
        if m.get('eipChargeType') is not None:
            self.eip_charge_type = m.get('eipChargeType')
        if m.get('eipPurchaseType') is not None:
            self.eip_purchase_type = m.get('eipPurchaseType')
        if m.get('eipBandwidth') is not None:
            self.eip_bandwidth = m.get('eipBandwidth')
        return self
