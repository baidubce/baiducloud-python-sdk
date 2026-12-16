"""
Request entity for RemoveFromWhitelistRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class RemoveFromWhitelistRequest(AbstractModel):
    """
    Request entity for RemoveFromWhitelistRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, security_ips):
        """
        Initialize RemoveFromWhitelistRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param security_ips: 待删除的白名单IP列表
        :type security_ips: List[str] (required)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.security_ips = security_ips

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
        if self.security_ips is not None:
            result['securityIps'] = self.security_ips
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RemoveFromWhitelistRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('securityIps') is not None:
            self.security_ips = m.get('securityIps')
        return self
