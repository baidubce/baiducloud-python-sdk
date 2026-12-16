"""
Member information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Member(AbstractModel):
    """
    Member
    """

    def __init__(
        self,
        member_id=None,
        mongo_status=None,
        mongo_type=None,
        readonly=None,
        zone_name=None,
        ip=None,
        mongo_host=None,
    ):
        """
        Initialize Member instance.

        :param member_id:
        :type member_id: str (optional)

        :param mongo_status:
        :type mongo_status: str (optional)

        :param mongo_type:
        :type mongo_type: str (optional)

        :param readonly:
        :type readonly: str (optional)

        :param zone_name:
        :type zone_name: str (optional)

        :param ip:
        :type ip: str (optional)

        :param mongo_host:
        :type mongo_host: str (optional)
        """
        super().__init__()
        self.member_id = member_id
        self.mongo_status = mongo_status
        self.mongo_type = mongo_type
        self.readonly = readonly
        self.zone_name = zone_name
        self.ip = ip
        self.mongo_host = mongo_host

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
        if self.member_id is not None:
            result['memberId'] = self.member_id
        if self.mongo_status is not None:
            result['mongoStatus'] = self.mongo_status
        if self.mongo_type is not None:
            result['mongoType'] = self.mongo_type
        if self.readonly is not None:
            result['readonly'] = self.readonly
        if self.zone_name is not None:
            result['zoneName'] = self.zone_name
        if self.ip is not None:
            result['ip'] = self.ip
        if self.mongo_host is not None:
            result['mongoHost'] = self.mongo_host
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Member

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('memberId') is not None:
            self.member_id = m.get('memberId')
        if m.get('mongoStatus') is not None:
            self.mongo_status = m.get('mongoStatus')
        if m.get('mongoType') is not None:
            self.mongo_type = m.get('mongoType')
        if m.get('readonly') is not None:
            self.readonly = m.get('readonly')
        if m.get('zoneName') is not None:
            self.zone_name = m.get('zoneName')
        if m.get('ip') is not None:
            self.ip = m.get('ip')
        if m.get('mongoHost') is not None:
            self.mongo_host = m.get('mongoHost')
        return self
