# -*- coding: utf-8 -*-
"""
VpcConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class VpcConfig(AbstractModel):
    """
    VpcConfig
    """

    def __init__(self, vpc_id=None, subnet_ids=None, security_group_ids=None):
        """
        Initialize VpcConfig instance.

        :param vpc_id: 要绑定的VpcID
        :type vpc_id: str (optional)

        :param subnet_ids: 绑定的子网列表
        :type subnet_ids: List[str] (optional)

        :param security_group_ids: 绑定的安全组列表
        :type security_group_ids: List[str] (optional)
        """
        super(VpcConfig, self).__init__()
        self.vpc_id = vpc_id
        self.subnet_ids = subnet_ids
        self.security_group_ids = security_group_ids

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super(VpcConfig, self).to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id
        if self.subnet_ids is not None:
            result['SubnetIds'] = self.subnet_ids
        if self.security_group_ids is not None:
            result['SecurityGroupIds'] = self.security_group_ids
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: VpcConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')
        if m.get('SubnetIds') is not None:
            self.subnet_ids = m.get('SubnetIds')
        if m.get('SecurityGroupIds') is not None:
            self.security_group_ids = m.get('SecurityGroupIds')
        return self
