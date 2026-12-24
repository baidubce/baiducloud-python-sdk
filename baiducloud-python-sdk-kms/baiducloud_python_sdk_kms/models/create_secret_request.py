"""
Request entity for CreateSecretRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_kms.models.account_model import AccountModel


class CreateSecretRequest(AbstractModel):
    """
    Request entity for CreateSecretRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        secrete_name,
        secret_type,
        secret_data,
        accounts,
        accounts_account,
        accounts_password,
        user_name,
        kms_key_id=None,
        rds_instance_id=None,
        bcc_instance_id=None,
        description=None,
        rotate_enable=None,
        rotate_interval=None,
        secret_version=None,
        password=None,
        private_key=None,
        public_key=None,
    ):
        """
        Initialize CreateSecretRequest request entity.

        :param secrete_name: secrete_name parameter
        :type secrete_name: str (required)

        :param secret_type: secret_type parameter
        :type secret_type: str (required)

        :param secret_data: 凭据值。通用凭据可传字符串或序列化后的键值对 JSON。官网同时定义了 RDS 和 BCC 的结构化值，见下表。
        :type secret_data: str (required)

        :param kms_key_id: 用于加密凭据的 KMS 密钥 ID。
        :type kms_key_id: str (optional)

        :param rds_instance_id: 托管 RDS 凭据关联的实例 ID。
        :type rds_instance_id: str (optional)

        :param bcc_instance_id: 托管 BCC 凭据关联的实例 ID。
        :type bcc_instance_id: str (optional)

        :param description: 凭据描述。
        :type description: str (optional)

        :param rotate_enable: 是否开启轮转。
        :type rotate_enable: bool (optional)

        :param rotate_interval: 轮转周期。
        :type rotate_interval: int (optional)

        :param secret_version: 初始凭据版本。
        :type secret_version: str (optional)

        :param accounts: RDS：账户列表，最多 2 个。
        :type accounts: List[AccountModel] (required)

        :param accounts_account: accounts_account parameter
        :type accounts_account: str (required)

        :param accounts_password: RDS：密码，8–32 个字符，至少包含大写字母、小写字母、数字、特殊字符中的两类；特殊字符限 `!@#$%^*()`。
        :type accounts_password: str (required)

        :param user_name: user_name parameter
        :type user_name: str (required)

        :param password: BCC：登录密码，与 SSH 密钥对二选一；特殊字符限 `!@#$%^*()`。
        :type password: str (optional)

        :param private_key: BCC：SSH 私钥；官网说明密钥材料为 DER 编码的十六进制形式。
        :type private_key: str (optional)

        :param public_key: BCC：SSH 公钥。
        :type public_key: str (optional)
        """
        super().__init__()
        self.secrete_name = secrete_name
        self.secret_type = secret_type
        self.secret_data = secret_data
        self.kms_key_id = kms_key_id
        self.rds_instance_id = rds_instance_id
        self.bcc_instance_id = bcc_instance_id
        self.description = description
        self.rotate_enable = rotate_enable
        self.rotate_interval = rotate_interval
        self.secret_version = secret_version
        self.accounts = accounts
        self.accounts_account = accounts_account
        self.accounts_password = accounts_password
        self.user_name = user_name
        self.password = password
        self.private_key = private_key
        self.public_key = public_key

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
        if self.secrete_name is not None:
            result['SecreteName'] = self.secrete_name
        if self.secret_type is not None:
            result['SecretType'] = self.secret_type
        if self.secret_data is not None:
            result['SecretData'] = self.secret_data
        if self.kms_key_id is not None:
            result['KmsKeyId'] = self.kms_key_id
        if self.rds_instance_id is not None:
            result['RdsInstanceId'] = self.rds_instance_id
        if self.bcc_instance_id is not None:
            result['BccInstanceId'] = self.bcc_instance_id
        if self.description is not None:
            result['Description'] = self.description
        if self.rotate_enable is not None:
            result['RotateEnable'] = self.rotate_enable
        if self.rotate_interval is not None:
            result['RotateInterval'] = self.rotate_interval
        if self.secret_version is not None:
            result['SecretVersion'] = self.secret_version
        if self.accounts is not None:
            result['Accounts'] = [i.to_dict() for i in self.accounts]
        if self.accounts_account is not None:
            result['Accounts[].Account'] = self.accounts_account
        if self.accounts_password is not None:
            result['Accounts[].Password'] = self.accounts_password
        if self.user_name is not None:
            result['UserName'] = self.user_name
        if self.password is not None:
            result['Password'] = self.password
        if self.private_key is not None:
            result['PrivateKey'] = self.private_key
        if self.public_key is not None:
            result['PublicKey'] = self.public_key
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateSecretRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('SecreteName') is not None:
            self.secrete_name = m.get('SecreteName')
        if m.get('SecretType') is not None:
            self.secret_type = m.get('SecretType')
        if m.get('SecretData') is not None:
            self.secret_data = m.get('SecretData')
        if m.get('KmsKeyId') is not None:
            self.kms_key_id = m.get('KmsKeyId')
        if m.get('RdsInstanceId') is not None:
            self.rds_instance_id = m.get('RdsInstanceId')
        if m.get('BccInstanceId') is not None:
            self.bcc_instance_id = m.get('BccInstanceId')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('RotateEnable') is not None:
            self.rotate_enable = m.get('RotateEnable')
        if m.get('RotateInterval') is not None:
            self.rotate_interval = m.get('RotateInterval')
        if m.get('SecretVersion') is not None:
            self.secret_version = m.get('SecretVersion')
        if m.get('Accounts') is not None:
            self.accounts = [AccountModel().from_dict(i) for i in m.get('Accounts')]
        if m.get('Accounts[].Account') is not None:
            self.accounts_account = m.get('Accounts[].Account')
        if m.get('Accounts[].Password') is not None:
            self.accounts_password = m.get('Accounts[].Password')
        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')
        if m.get('Password') is not None:
            self.password = m.get('Password')
        if m.get('PrivateKey') is not None:
            self.private_key = m.get('PrivateKey')
        if m.get('PublicKey') is not None:
            self.public_key = m.get('PublicKey')
        return self
