"""
AgentApiPrivateNetwork information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AgentApiPrivateNetwork(AbstractModel):
    """
    AgentApiPrivateNetwork
    """

    def __init__(self, region=None, vpc_id=None):
        """
        Initialize AgentApiPrivateNetwork instance.

        :param region: VPC 所在地域，例如 bj。使用私网时必填。
        :type region: str (optional)

        :param vpc_id: VPC ID。使用私网时必填。
        :type vpc_id: str (optional)
        """
        super().__init__()
        self.region = region
        self.vpc_id = vpc_id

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
        if self.region is not None:
            result['region'] = self.region
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AgentApiPrivateNetwork

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')
        return self
