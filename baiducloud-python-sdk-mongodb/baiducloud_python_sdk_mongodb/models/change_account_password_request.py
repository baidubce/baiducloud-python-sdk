"""
Request entity for ChangeAccountPasswordRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ChangeAccountPasswordRequest(AbstractModel):
    """
    Request entity for ChangeAccountPasswordRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, account_password, account_name=None):
        """
        Initialize ChangeAccountPasswordRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param account_password: account_password parameter
        :type account_password: str (required)

        :param account_name: 用户名称，默认为root
        :type account_name: str (optional)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.account_password = account_password
        self.account_name = account_name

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
        if self.account_password is not None:
            result['accountPassword'] = self.account_password
        if self.account_name is not None:
            result['accountName'] = self.account_name
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ChangeAccountPasswordRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('accountPassword') is not None:
            self.account_password = m.get('accountPassword')
        if m.get('accountName') is not None:
            self.account_name = m.get('accountName')
        return self
