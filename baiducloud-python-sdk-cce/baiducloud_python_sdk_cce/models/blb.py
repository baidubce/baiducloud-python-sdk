"""
BLB information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class BLB(AbstractModel):
    """
    BLB
    """

    def __init__(self, id=None, vpc_ip=None, eip=None):
        """
        Initialize BLB instance.

        :param id: BLB ID
        :type id: str (optional)

        :param vpc_ip: VPC IP 地址
        :type vpc_ip: str (optional)

        :param eip: EIP 地址
        :type eip: str (optional)
        """
        super().__init__()
        self.id = id
        self.vpc_ip = vpc_ip
        self.eip = eip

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
        if self.id is not None:
            result['id'] = self.id
        if self.vpc_ip is not None:
            result['vpcIP'] = self.vpc_ip
        if self.eip is not None:
            result['eip'] = self.eip
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BLB

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('vpcIP') is not None:
            self.vpc_ip = m.get('vpcIP')
        if m.get('eip') is not None:
            self.eip = m.get('eip')
        return self
