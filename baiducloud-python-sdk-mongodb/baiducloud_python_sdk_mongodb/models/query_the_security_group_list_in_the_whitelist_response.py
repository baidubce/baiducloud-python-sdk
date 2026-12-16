"""
Request entity for QueryTheSecurityGroupListInTheWhitelistResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_mongodb.models.security_group_model import SecurityGroupModel


class QueryTheSecurityGroupListInTheWhitelistResponse(BceResponse):
    """
    QueryTheSecurityGroupListInTheWhitelistResponse
    """

    def __init__(
        self,
        security_groups=None,
        security_groups_short_id=None,
        security_groups_uuid=None,
        security_groups_name=None,
        security_groups_desc=None,
        security_groups_vpc_id=None,
    ):
        """
        Initialize QueryTheSecurityGroupListInTheWhitelistResponse response.

        :param security_groups: 当前实例已关联的安全组列表。
        :type security_groups: List[SecurityGroupModel] (optional)

        :param security_groups_short_id: 安全组短 ID。
        :type security_groups_short_id: str (optional)

        :param security_groups_uuid: 安全组 UUID。
        :type security_groups_uuid: str (optional)

        :param security_groups_name: 安全组名称。
        :type security_groups_name: str (optional)

        :param security_groups_desc: 安全组描述。
        :type security_groups_desc: str (optional)

        :param security_groups_vpc_id: 安全组所属 VPC ID。
        :type security_groups_vpc_id: str (optional)
        """
        super().__init__()
        self.security_groups = security_groups
        self.security_groups_short_id = security_groups_short_id
        self.security_groups_uuid = security_groups_uuid
        self.security_groups_name = security_groups_name
        self.security_groups_desc = security_groups_desc
        self.security_groups_vpc_id = security_groups_vpc_id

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
        if self.security_groups is not None:
            result['securityGroups'] = [i.to_dict() for i in self.security_groups]
        if self.security_groups_short_id is not None:
            result['securityGroups[].shortId'] = self.security_groups_short_id
        if self.security_groups_uuid is not None:
            result['securityGroups[].uuid'] = self.security_groups_uuid
        if self.security_groups_name is not None:
            result['securityGroups[].name'] = self.security_groups_name
        if self.security_groups_desc is not None:
            result['securityGroups[].desc'] = self.security_groups_desc
        if self.security_groups_vpc_id is not None:
            result['securityGroups[].vpcId'] = self.security_groups_vpc_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryTheSecurityGroupListInTheWhitelistResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('securityGroups') is not None:
            self.security_groups = [SecurityGroupModel().from_dict(i) for i in m.get('securityGroups')]
        if m.get('securityGroups[].shortId') is not None:
            self.security_groups_short_id = m.get('securityGroups[].shortId')
        if m.get('securityGroups[].uuid') is not None:
            self.security_groups_uuid = m.get('securityGroups[].uuid')
        if m.get('securityGroups[].name') is not None:
            self.security_groups_name = m.get('securityGroups[].name')
        if m.get('securityGroups[].desc') is not None:
            self.security_groups_desc = m.get('securityGroups[].desc')
        if m.get('securityGroups[].vpcId') is not None:
            self.security_groups_vpc_id = m.get('securityGroups[].vpcId')
        return self
