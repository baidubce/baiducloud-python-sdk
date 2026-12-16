"""
Request entity for CreateWhitelistGroupingRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateWhitelistGroupingRequest(AbstractModel):
    """
    Request entity for CreateWhitelistGroupingRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, name, ips):
        """
        Initialize CreateWhitelistGroupingRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param name: 分组名称，例如“测试分组”“生产分组”。
        :type name: str (required)

        :param ips: IP 地址列表，支持 IPv4 和 CIDR 网段。
        :type ips: List[str] (required)
        """
        super().__init__()
        self.instance_id = instance_id
        self.name = name
        self.ips = ips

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
        if self.name is not None:
            result['name'] = self.name
        if self.ips is not None:
            result['ips'] = self.ips
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateWhitelistGroupingRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('ips') is not None:
            self.ips = m.get('ips')
        return self
