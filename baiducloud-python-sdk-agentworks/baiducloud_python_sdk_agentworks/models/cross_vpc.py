"""
CrossVPC information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CrossVPC(AbstractModel):
    """
    CrossVPC
    """

    def __init__(self, vpc_id=None, subnet_id=None, security_group_id=None, route_all_traffic=None):
        """
        Initialize CrossVPC instance.

        :param vpc_id: 用户 VPC ID，必须属于当前鉴权账号。
        :type vpc_id: str (optional)

        :param subnet_id: 子网 ID，必须属于该 VPC，剩余可用 IP 不少于网关副本数。
        :type subnet_id: str (optional)

        :param security_group_id: 安全组 ID，必须属于该 VPC。
        :type security_group_id: str (optional)

        :param route_all_traffic: route_all_traffic attribute
        :type route_all_traffic: bool (optional)
        """
        super().__init__()
        self.vpc_id = vpc_id
        self.subnet_id = subnet_id
        self.security_group_id = security_group_id
        self.route_all_traffic = route_all_traffic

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
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        if self.subnet_id is not None:
            result['subnetId'] = self.subnet_id
        if self.security_group_id is not None:
            result['securityGroupId'] = self.security_group_id
        if self.route_all_traffic is not None:
            result['routeAllTraffic'] = self.route_all_traffic
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CrossVPC

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        if m.get('subnetId') is not None:
            self.subnet_id = m.get('subnetId')
        if m.get('securityGroupId') is not None:
            self.security_group_id = m.get('securityGroupId')
        if m.get('routeAllTraffic') is not None:
            self.route_all_traffic = m.get('routeAllTraffic')
        return self
