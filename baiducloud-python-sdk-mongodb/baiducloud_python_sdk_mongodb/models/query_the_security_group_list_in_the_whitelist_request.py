"""
Request entity for QueryTheSecurityGroupListInTheWhitelistRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryTheSecurityGroupListInTheWhitelistRequest(AbstractModel):
    """
    Request entity for QueryTheSecurityGroupListInTheWhitelistRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, list_security_groups_in_whitelist):
        """
        Initialize QueryTheSecurityGroupListInTheWhitelistRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param list_security_groups_in_whitelist: list_security_groups_in_whitelist parameter
        :type list_security_groups_in_whitelist: str (required)
        """
        super().__init__()
        self.instance_id = instance_id
        self.list_security_groups_in_whitelist = list_security_groups_in_whitelist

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryTheSecurityGroupListInTheWhitelistRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('listSecurityGroupsInWhitelist') is not None:
            self.list_security_groups_in_whitelist = m.get('listSecurityGroupsInWhitelist')
        return self
