"""
Response model for ListSecretsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ListSecretsResponse(BceResponse):
    """
    ListSecretsResponse
    """

    def __init__(
        self,
        page_number=None,
        page_size=None,
        total_count=None,
        secrets_list=None,
        secrets_list_secret_id=None,
        secrets_list_secret_name=None,
        secrets_list_secret_version=None,
        secrets_list_secret_type=None,
        secrets_list_secret_status=None,
        secrets_list_schedule_delete_time=None,
        secrets_list_update_time=None,
        secrets_list_next_rotate_time=None,
        secrets_list_rotate_enabled=None,
        secrets_list_rotate_interval=None,
    ):
        """
        Initialize ListSecretsResponse response.

        :param page_number: 返回页号，对应请求中的 `pageNo`。
        :type page_number: int (optional)

        :param page_size: 页面大小。
        :type page_size: int (optional)

        :param total_count: 凭据总数。
        :type total_count: int (optional)

        :param secrets_list: 凭据列表，元素字段如下。
        :type secrets_list: List[object] (optional)

        :param secrets_list_secret_id: 凭据 ID。
        :type secrets_list_secret_id: str (optional)

        :param secrets_list_secret_name: 凭据名称。
        :type secrets_list_secret_name: str (optional)

        :param secrets_list_secret_version: 凭据版本。
        :type secrets_list_secret_version: str (optional)

        :param secrets_list_secret_type: 凭据类型：`Generic`、`BCC`、`RDS`。
        :type secrets_list_secret_type: str (optional)

        :param secrets_list_secret_status: 凭据状态：`Enabled`、`Disabled`、`PendingDeletion`。
        :type secrets_list_secret_status: str (optional)

        :param secrets_list_schedule_delete_time: 计划删除时间。
        :type secrets_list_schedule_delete_time: str (optional)

        :param secrets_list_update_time: 最近一次轮转时间，未轮转时与创建时间一致。
        :type secrets_list_update_time: str (optional)

        :param secrets_list_next_rotate_time: 下次轮转时间；官网说明未轮转时与创建时间一致。
        :type secrets_list_next_rotate_time: str (optional)

        :param secrets_list_rotate_enabled: 是否开启轮转。
        :type secrets_list_rotate_enabled: bool (optional)

        :param secrets_list_rotate_interval: 轮转周期；官网列出 7–365，关闭时的示例值为 `0`。
        :type secrets_list_rotate_interval: int (optional)
        """
        super().__init__()
        self.page_number = page_number
        self.page_size = page_size
        self.total_count = total_count
        self.secrets_list = secrets_list
        self.secrets_list_secret_id = secrets_list_secret_id
        self.secrets_list_secret_name = secrets_list_secret_name
        self.secrets_list_secret_version = secrets_list_secret_version
        self.secrets_list_secret_type = secrets_list_secret_type
        self.secrets_list_secret_status = secrets_list_secret_status
        self.secrets_list_schedule_delete_time = secrets_list_schedule_delete_time
        self.secrets_list_update_time = secrets_list_update_time
        self.secrets_list_next_rotate_time = secrets_list_next_rotate_time
        self.secrets_list_rotate_enabled = secrets_list_rotate_enabled
        self.secrets_list_rotate_interval = secrets_list_rotate_interval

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
        if self.page_number is not None:
            result['pageNumber'] = self.page_number
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.secrets_list is not None:
            result['secretsList'] = self.secrets_list
        if self.secrets_list_secret_id is not None:
            result['secretsList[].SecretId'] = self.secrets_list_secret_id
        if self.secrets_list_secret_name is not None:
            result['secretsList[].SecretName'] = self.secrets_list_secret_name
        if self.secrets_list_secret_version is not None:
            result['secretsList[].SecretVersion'] = self.secrets_list_secret_version
        if self.secrets_list_secret_type is not None:
            result['secretsList[].SecretType'] = self.secrets_list_secret_type
        if self.secrets_list_secret_status is not None:
            result['secretsList[].SecretStatus'] = self.secrets_list_secret_status
        if self.secrets_list_schedule_delete_time is not None:
            result['secretsList[].ScheduleDeleteTime'] = self.secrets_list_schedule_delete_time
        if self.secrets_list_update_time is not None:
            result['secretsList[].UpdateTime'] = self.secrets_list_update_time
        if self.secrets_list_next_rotate_time is not None:
            result['secretsList[].NextRotateTime'] = self.secrets_list_next_rotate_time
        if self.secrets_list_rotate_enabled is not None:
            result['secretsList[].RotateEnabled'] = self.secrets_list_rotate_enabled
        if self.secrets_list_rotate_interval is not None:
            result['secretsList[].RotateInterval'] = self.secrets_list_rotate_interval
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListSecretsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('secretsList') is not None:
            self.secrets_list = m.get('secretsList')
        if m.get('secretsList[].SecretId') is not None:
            self.secrets_list_secret_id = m.get('secretsList[].SecretId')
        if m.get('secretsList[].SecretName') is not None:
            self.secrets_list_secret_name = m.get('secretsList[].SecretName')
        if m.get('secretsList[].SecretVersion') is not None:
            self.secrets_list_secret_version = m.get('secretsList[].SecretVersion')
        if m.get('secretsList[].SecretType') is not None:
            self.secrets_list_secret_type = m.get('secretsList[].SecretType')
        if m.get('secretsList[].SecretStatus') is not None:
            self.secrets_list_secret_status = m.get('secretsList[].SecretStatus')
        if m.get('secretsList[].ScheduleDeleteTime') is not None:
            self.secrets_list_schedule_delete_time = m.get('secretsList[].ScheduleDeleteTime')
        if m.get('secretsList[].UpdateTime') is not None:
            self.secrets_list_update_time = m.get('secretsList[].UpdateTime')
        if m.get('secretsList[].NextRotateTime') is not None:
            self.secrets_list_next_rotate_time = m.get('secretsList[].NextRotateTime')
        if m.get('secretsList[].RotateEnabled') is not None:
            self.secrets_list_rotate_enabled = m.get('secretsList[].RotateEnabled')
        if m.get('secretsList[].RotateInterval') is not None:
            self.secrets_list_rotate_interval = m.get('secretsList[].RotateInterval')
        return self
