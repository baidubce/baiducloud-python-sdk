"""
SecretBccModel information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SecretBccModel(AbstractModel):
    """
    SecretBccModel
    """

    def __init__(self, user_name=None, password=None, private_key=None, public_key=None, finger_print=None):
        """
        Initialize SecretBccModel instance.

        :param user_name: BCC 账户名。
        :type user_name: str (optional)

        :param password: BCC 密码。
        :type password: str (optional)

        :param private_key: SSH 私钥，与密码不同时返回。
        :type private_key: str (optional)

        :param public_key: SSH 公钥，与密码不同时返回。
        :type public_key: str (optional)

        :param finger_print: SSH 密钥对指纹，与密码不同时返回。
        :type finger_print: str (optional)
        """
        super().__init__()
        self.user_name = user_name
        self.password = password
        self.private_key = private_key
        self.public_key = public_key
        self.finger_print = finger_print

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
        if self.user_name is not None:
            result['UserName'] = self.user_name
        if self.password is not None:
            result['Password'] = self.password
        if self.private_key is not None:
            result['PrivateKey'] = self.private_key
        if self.public_key is not None:
            result['PublicKey'] = self.public_key
        if self.finger_print is not None:
            result['FingerPrint'] = self.finger_print
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SecretBccModel

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')
        if m.get('Password') is not None:
            self.password = m.get('Password')
        if m.get('PrivateKey') is not None:
            self.private_key = m.get('PrivateKey')
        if m.get('PublicKey') is not None:
            self.public_key = m.get('PublicKey')
        if m.get('FingerPrint') is not None:
            self.finger_print = m.get('FingerPrint')
        return self
