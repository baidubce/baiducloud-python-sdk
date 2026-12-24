"""
Response model for GetSecretValueResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_kms.models.secret_rds_model import SecretRdsModel
from baiducloud_python_sdk_kms.models.secret_bcc_model import SecretBccModel


class GetSecretValueResponse(BceResponse):
    """
    GetSecretValueResponse
    """

    def __init__(
        self,
        secret_id=None,
        secret_version=None,
        secret_generic_data=None,
        secret_rds_data=None,
        secret_rds_data_account=None,
        secret_rds_data_password=None,
        secret_bcc_data=None,
        secret_bcc_data_user_name=None,
        secret_bcc_data_password=None,
        secret_bcc_data_private_key=None,
        secret_bcc_data_public_key=None,
        secret_bcc_data_finger_print=None,
        rotate_account=None,
    ):
        """
        Initialize GetSecretValueResponse response.

        :param secret_id: 凭据 ID。
        :type secret_id: str (optional)

        :param secret_version: 返回的凭据版本。
        :type secret_version: str (optional)

        :param secret_generic_data: 通用凭据内容，仅通用类型时返回。
        :type secret_generic_data: str (optional)

        :param secret_rds_data: RDS 凭据内容，仅 RDS 类型时返回。
        :type secret_rds_data: List[SecretRdsModel] (optional)

        :param secret_rds_data_account: RDS 账户名。
        :type secret_rds_data_account: str (optional)

        :param secret_rds_data_password: RDS 账户密码。
        :type secret_rds_data_password: str (optional)

        :param secret_bcc_data: BCC 凭据内容，仅 BCC 类型时返回。
        :type secret_bcc_data: List[SecretBccModel] (optional)

        :param secret_bcc_data_user_name: BCC 账户名。
        :type secret_bcc_data_user_name: str (optional)

        :param secret_bcc_data_password: BCC 密码。
        :type secret_bcc_data_password: str (optional)

        :param secret_bcc_data_private_key: SSH 私钥，与密码不同时返回。
        :type secret_bcc_data_private_key: str (optional)

        :param secret_bcc_data_public_key: SSH 公钥，与密码不同时返回。
        :type secret_bcc_data_public_key: str (optional)

        :param secret_bcc_data_finger_print: SSH 密钥对指纹，与密码不同时返回。
        :type secret_bcc_data_finger_print: str (optional)

        :param rotate_account: 处于轮转周期的账号。
        :type rotate_account: str (optional)
        """
        super().__init__()
        self.secret_id = secret_id
        self.secret_version = secret_version
        self.secret_generic_data = secret_generic_data
        self.secret_rds_data = secret_rds_data
        self.secret_rds_data_account = secret_rds_data_account
        self.secret_rds_data_password = secret_rds_data_password
        self.secret_bcc_data = secret_bcc_data
        self.secret_bcc_data_user_name = secret_bcc_data_user_name
        self.secret_bcc_data_password = secret_bcc_data_password
        self.secret_bcc_data_private_key = secret_bcc_data_private_key
        self.secret_bcc_data_public_key = secret_bcc_data_public_key
        self.secret_bcc_data_finger_print = secret_bcc_data_finger_print
        self.rotate_account = rotate_account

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
        if self.secret_id is not None:
            result['SecretId'] = self.secret_id
        if self.secret_version is not None:
            result['SecretVersion'] = self.secret_version
        if self.secret_generic_data is not None:
            result['SecretGenericData'] = self.secret_generic_data
        if self.secret_rds_data is not None:
            result['SecretRdsData'] = [i.to_dict() for i in self.secret_rds_data]
        if self.secret_rds_data_account is not None:
            result['SecretRdsData[].Account'] = self.secret_rds_data_account
        if self.secret_rds_data_password is not None:
            result['SecretRdsData[].Password'] = self.secret_rds_data_password
        if self.secret_bcc_data is not None:
            result['SecretBccData'] = [i.to_dict() for i in self.secret_bcc_data]
        if self.secret_bcc_data_user_name is not None:
            result['SecretBccData[].UserName'] = self.secret_bcc_data_user_name
        if self.secret_bcc_data_password is not None:
            result['SecretBccData[].Password'] = self.secret_bcc_data_password
        if self.secret_bcc_data_private_key is not None:
            result['SecretBccData[].PrivateKey'] = self.secret_bcc_data_private_key
        if self.secret_bcc_data_public_key is not None:
            result['SecretBccData[].PublicKey'] = self.secret_bcc_data_public_key
        if self.secret_bcc_data_finger_print is not None:
            result['SecretBccData[].FingerPrint'] = self.secret_bcc_data_finger_print
        if self.rotate_account is not None:
            result['RotateAccount'] = self.rotate_account
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetSecretValueResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('SecretId') is not None:
            self.secret_id = m.get('SecretId')
        if m.get('SecretVersion') is not None:
            self.secret_version = m.get('SecretVersion')
        if m.get('SecretGenericData') is not None:
            self.secret_generic_data = m.get('SecretGenericData')
        if m.get('SecretRdsData') is not None:
            self.secret_rds_data = [SecretRdsModel().from_dict(i) for i in m.get('SecretRdsData')]
        if m.get('SecretRdsData[].Account') is not None:
            self.secret_rds_data_account = m.get('SecretRdsData[].Account')
        if m.get('SecretRdsData[].Password') is not None:
            self.secret_rds_data_password = m.get('SecretRdsData[].Password')
        if m.get('SecretBccData') is not None:
            self.secret_bcc_data = [SecretBccModel().from_dict(i) for i in m.get('SecretBccData')]
        if m.get('SecretBccData[].UserName') is not None:
            self.secret_bcc_data_user_name = m.get('SecretBccData[].UserName')
        if m.get('SecretBccData[].Password') is not None:
            self.secret_bcc_data_password = m.get('SecretBccData[].Password')
        if m.get('SecretBccData[].PrivateKey') is not None:
            self.secret_bcc_data_private_key = m.get('SecretBccData[].PrivateKey')
        if m.get('SecretBccData[].PublicKey') is not None:
            self.secret_bcc_data_public_key = m.get('SecretBccData[].PublicKey')
        if m.get('SecretBccData[].FingerPrint') is not None:
            self.secret_bcc_data_finger_print = m.get('SecretBccData[].FingerPrint')
        if m.get('RotateAccount') is not None:
            self.rotate_account = m.get('RotateAccount')
        return self
