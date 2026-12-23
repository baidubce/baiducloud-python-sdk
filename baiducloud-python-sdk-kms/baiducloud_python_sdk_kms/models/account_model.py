"""
AccountModel information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AccountModel(AbstractModel):
    """
    AccountModel
    """

    def __init__(self, account=None, password=None):
        """
        Initialize AccountModel instance.

        :param account: account attribute
        :type account: str (optional)

        :param password: RDS：密码，8–32 个字符，至少包含大写字母、小写字母、数字、特殊字符中的两类；特殊字符限 `!@#$%^*()`。
        :type password: str (optional)
        """
        super().__init__()
        self.account = account
        self.password = password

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
        if self.account is not None:
            result['Account'] = self.account
        if self.password is not None:
            result['Password'] = self.password
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AccountModel

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Account') is not None:
            self.account = m.get('Account')
        if m.get('Password') is not None:
            self.password = m.get('Password')
        return self
