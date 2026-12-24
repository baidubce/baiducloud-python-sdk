"""
Response model for GetSecretInfoResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GetSecretInfoResponse(BceResponse):
    """
    GetSecretInfoResponse
    """

    def __init__(
        self,
        secret_id=None,
        secret_name=None,
        secret_type=None,
        secret_status=None,
        kms_key_id=None,
        description=None,
        create_time=None,
        update_time=None,
        prev_rotate_time=None,
        bcc_instance_id=None,
        rds_instance_id=None,
        account_mode=None,
        generic_secret_list=None,
        generic_secret_list_version=None,
        generic_secret_list_status=None,
        generic_secret_list_create_time=None,
        bcc_secret_list=None,
        rds_secret_list=None,
        rotate_enabled=None,
        rotate_interval=None,
    ):
        """
        Initialize GetSecretInfoResponse response.

        :param secret_id: 凭据 ID。
        :type secret_id: str (optional)

        :param secret_name: 凭据名称。
        :type secret_name: str (optional)

        :param secret_type: `Generic`、`RDS` 或 `BCC`。
        :type secret_type: str (optional)

        :param secret_status: `Enabled`、`Disabled` 或 `PendingDeletion`。
        :type secret_status: str (optional)

        :param kms_key_id: 密钥 ID；空字符串表示系统托管密钥。
        :type kms_key_id: str (optional)

        :param description: 凭据描述。
        :type description: str (optional)

        :param create_time: 创建时间。
        :type create_time: str (optional)

        :param update_time: 最近更新时间。
        :type update_time: str (optional)

        :param prev_rotate_time: 最近一次轮转时间；官网示例未轮转时为 `-`。
        :type prev_rotate_time: str (optional)

        :param bcc_instance_id: 关联的 BCC 实例 ID，BCC 类型时返回。
        :type bcc_instance_id: str (optional)

        :param rds_instance_id: 关联的 RDS 实例 ID，RDS 类型时返回。
        :type rds_instance_id: str (optional)

        :param account_mode: 账号模式：`0` 不区分、`1` 单账号、`2` 双账号。
        :type account_mode: int (optional)

        :param generic_secret_list: 通用凭据版本列表。
        :type generic_secret_list: List[object] (optional)

        :param generic_secret_list_version: 通用凭据版本。
        :type generic_secret_list_version: str (optional)

        :param generic_secret_list_status: `Current`（当前）、`Previous`（上一版本）或 `-`（其他）。
        :type generic_secret_list_status: str (optional)

        :param generic_secret_list_create_time: 该版本的创建时间。
        :type generic_secret_list_create_time: str (optional)

        :param bcc_secret_list: BCC 凭据列表。
        :type bcc_secret_list: List[str] (optional)

        :param rds_secret_list: RDS 凭据列表。
        :type rds_secret_list: List[str] (optional)

        :param rotate_enabled: 轮转开关；此字段见官网响应示例，未列入官网参数表。
        :type rotate_enabled: bool (optional)

        :param rotate_interval: 轮转周期；此字段见官网响应示例，未列入官网参数表。
        :type rotate_interval: int (optional)
        """
        super().__init__()
        self.secret_id = secret_id
        self.secret_name = secret_name
        self.secret_type = secret_type
        self.secret_status = secret_status
        self.kms_key_id = kms_key_id
        self.description = description
        self.create_time = create_time
        self.update_time = update_time
        self.prev_rotate_time = prev_rotate_time
        self.bcc_instance_id = bcc_instance_id
        self.rds_instance_id = rds_instance_id
        self.account_mode = account_mode
        self.generic_secret_list = generic_secret_list
        self.generic_secret_list_version = generic_secret_list_version
        self.generic_secret_list_status = generic_secret_list_status
        self.generic_secret_list_create_time = generic_secret_list_create_time
        self.bcc_secret_list = bcc_secret_list
        self.rds_secret_list = rds_secret_list
        self.rotate_enabled = rotate_enabled
        self.rotate_interval = rotate_interval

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
        if self.secret_name is not None:
            result['SecretName'] = self.secret_name
        if self.secret_type is not None:
            result['SecretType'] = self.secret_type
        if self.secret_status is not None:
            result['SecretStatus'] = self.secret_status
        if self.kms_key_id is not None:
            result['KmsKeyId'] = self.kms_key_id
        if self.description is not None:
            result['Description'] = self.description
        if self.create_time is not None:
            result['CreateTime'] = self.create_time
        if self.update_time is not None:
            result['UpdateTime'] = self.update_time
        if self.prev_rotate_time is not None:
            result['PrevRotateTime'] = self.prev_rotate_time
        if self.bcc_instance_id is not None:
            result['BccInstanceId'] = self.bcc_instance_id
        if self.rds_instance_id is not None:
            result['RdsInstanceId'] = self.rds_instance_id
        if self.account_mode is not None:
            result['AccountMode'] = self.account_mode
        if self.generic_secret_list is not None:
            result['GenericSecretList'] = self.generic_secret_list
        if self.generic_secret_list_version is not None:
            result['GenericSecretList[].version'] = self.generic_secret_list_version
        if self.generic_secret_list_status is not None:
            result['GenericSecretList[].status'] = self.generic_secret_list_status
        if self.generic_secret_list_create_time is not None:
            result['GenericSecretList[].createTime'] = self.generic_secret_list_create_time
        if self.bcc_secret_list is not None:
            result['BccSecretList'] = self.bcc_secret_list
        if self.rds_secret_list is not None:
            result['RdsSecretList'] = self.rds_secret_list
        if self.rotate_enabled is not None:
            result['RotateEnabled'] = self.rotate_enabled
        if self.rotate_interval is not None:
            result['RotateInterval'] = self.rotate_interval
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetSecretInfoResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('SecretId') is not None:
            self.secret_id = m.get('SecretId')
        if m.get('SecretName') is not None:
            self.secret_name = m.get('SecretName')
        if m.get('SecretType') is not None:
            self.secret_type = m.get('SecretType')
        if m.get('SecretStatus') is not None:
            self.secret_status = m.get('SecretStatus')
        if m.get('KmsKeyId') is not None:
            self.kms_key_id = m.get('KmsKeyId')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')
        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')
        if m.get('PrevRotateTime') is not None:
            self.prev_rotate_time = m.get('PrevRotateTime')
        if m.get('BccInstanceId') is not None:
            self.bcc_instance_id = m.get('BccInstanceId')
        if m.get('RdsInstanceId') is not None:
            self.rds_instance_id = m.get('RdsInstanceId')
        if m.get('AccountMode') is not None:
            self.account_mode = m.get('AccountMode')
        if m.get('GenericSecretList') is not None:
            self.generic_secret_list = m.get('GenericSecretList')
        if m.get('GenericSecretList[].version') is not None:
            self.generic_secret_list_version = m.get('GenericSecretList[].version')
        if m.get('GenericSecretList[].status') is not None:
            self.generic_secret_list_status = m.get('GenericSecretList[].status')
        if m.get('GenericSecretList[].createTime') is not None:
            self.generic_secret_list_create_time = m.get('GenericSecretList[].createTime')
        if m.get('BccSecretList') is not None:
            self.bcc_secret_list = m.get('BccSecretList')
        if m.get('RdsSecretList') is not None:
            self.rds_secret_list = m.get('RdsSecretList')
        if m.get('RotateEnabled') is not None:
            self.rotate_enabled = m.get('RotateEnabled')
        if m.get('RotateInterval') is not None:
            self.rotate_interval = m.get('RotateInterval')
        return self
