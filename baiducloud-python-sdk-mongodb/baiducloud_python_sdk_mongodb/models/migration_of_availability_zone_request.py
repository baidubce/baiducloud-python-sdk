"""
Request entity for MigrationOfAvailabilityZoneRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_mongodb.models.subnet_model import SubnetModel
from baiducloud_python_sdk_mongodb.models.member_mode import MemberMode


class MigrationOfAvailabilityZoneRequest(AbstractModel):
    """
    Request entity for MigrationOfAvailabilityZoneRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, subnets, subnet_id, zone_name, members, role):
        """
        Initialize MigrationOfAvailabilityZoneRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param subnets: subnets parameter
        :type subnets: SubnetModel (required)

        :param subnet_id: 子网短id
        :type subnet_id: str (required)

        :param zone_name: 可用区
        :type zone_name: str (required)

        :param members: members parameter
        :type members: MemberMode (required)

        :param role: 角色
        :type role: str (required)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.subnets = subnets
        self.subnet_id = subnet_id
        self.zone_name = zone_name
        self.members = members
        self.role = role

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
        if self.subnets is not None:
            result['subnets'] = self.subnets.to_dict()
        if self.subnet_id is not None:
            result['subnetId'] = self.subnet_id
        if self.zone_name is not None:
            result['zoneName'] = self.zone_name
        if self.members is not None:
            result['members'] = self.members.to_dict()
        if self.role is not None:
            result['role'] = self.role
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MigrationOfAvailabilityZoneRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('subnets') is not None:
            self.subnets = SubnetModel().from_dict(m.get('subnets'))
        if m.get('subnetId') is not None:
            self.subnet_id = m.get('subnetId')
        if m.get('zoneName') is not None:
            self.zone_name = m.get('zoneName')
        if m.get('members') is not None:
            self.members = MemberMode().from_dict(m.get('members'))
        if m.get('role') is not None:
            self.role = m.get('role')
        return self
