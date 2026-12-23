"""
SecretRdsModel information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SecretRdsModel(AbstractModel):
    """
    SecretRdsModel
    """

    def __init__(self, account=None, password=None):
        """
        Initialize SecretRdsModel instance.

        :param account: RDS 账户名。
        :type account: str (optional)

        :param password: RDS 账户密码。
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
        :rtype: SecretRdsModel

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Account') is not None:
            self.account = m.get('Account')
        if m.get('Password') is not None:
            self.password = m.get('Password')
        return self
