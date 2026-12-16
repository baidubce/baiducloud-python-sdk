"""
Request entity for QueryParameterTemplateApplicationRecordsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_mongodb.models.array import Array


class QueryParameterTemplateApplicationRecordsResponse(BceResponse):
    """
    QueryParameterTemplateApplicationRecordsResponse
    """

    def __init__(
        self,
        records=None,
        records_uuid=None,
        records_instance_name=None,
        records_instance_id=None,
        records_instance_uuid=None,
        records_region=None,
        records_zone=None,
        records_status=None,
        records_create_time=None,
        records_apply_time=None,
        records_deleted=None,
        total_count=None,
    ):
        """
        Initialize QueryParameterTemplateApplicationRecordsResponse response.

        :param records: records field
        :type records: Array (optional)

        :param records_uuid: 应用记录 ID。
        :type records_uuid: str (optional)

        :param records_instance_name: 实例名称。
        :type records_instance_name: str (optional)

        :param records_instance_id: 实例 ID。
        :type records_instance_id: str (optional)

        :param records_instance_uuid: 实例 UUID。
        :type records_instance_uuid: str (optional)

        :param records_region: 实例所在地域。
        :type records_region: str (optional)

        :param records_zone: 实例所在可用区。
        :type records_zone: str (optional)

        :param records_status: 应用状态。取值：`applying`：应用中；`success`：成功；`failed`：失败。
        :type records_status: str (optional)

        :param records_create_time: 应用记录创建时间。
        :type records_create_time: str (optional)

        :param records_apply_time: 参数模板实际生效时间。状态为 `applying` 时为空。
        :type records_apply_time: str (optional)

        :param records_deleted: 实例是否已删除。
        :type records_deleted: bool (optional)

        :param total_count: 应用记录总数。
        :type total_count: int (optional)
        """
        super().__init__()
        self.records = records
        self.records_uuid = records_uuid
        self.records_instance_name = records_instance_name
        self.records_instance_id = records_instance_id
        self.records_instance_uuid = records_instance_uuid
        self.records_region = records_region
        self.records_zone = records_zone
        self.records_status = records_status
        self.records_create_time = records_create_time
        self.records_apply_time = records_apply_time
        self.records_deleted = records_deleted
        self.total_count = total_count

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
        if self.records is not None:
            result['records'] = self.records.to_dict()
        if self.records_uuid is not None:
            result['records[].uuid'] = self.records_uuid
        if self.records_instance_name is not None:
            result['records[].instanceName'] = self.records_instance_name
        if self.records_instance_id is not None:
            result['records[].instanceId'] = self.records_instance_id
        if self.records_instance_uuid is not None:
            result['records[].instanceUuid'] = self.records_instance_uuid
        if self.records_region is not None:
            result['records[].region'] = self.records_region
        if self.records_zone is not None:
            result['records[].zone'] = self.records_zone
        if self.records_status is not None:
            result['records[].status'] = self.records_status
        if self.records_create_time is not None:
            result['records[].createTime'] = self.records_create_time
        if self.records_apply_time is not None:
            result['records[].applyTime'] = self.records_apply_time
        if self.records_deleted is not None:
            result['records[].deleted'] = self.records_deleted
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryParameterTemplateApplicationRecordsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('records') is not None:
            self.records = Array().from_dict(m.get('records'))
        if m.get('records[].uuid') is not None:
            self.records_uuid = m.get('records[].uuid')
        if m.get('records[].instanceName') is not None:
            self.records_instance_name = m.get('records[].instanceName')
        if m.get('records[].instanceId') is not None:
            self.records_instance_id = m.get('records[].instanceId')
        if m.get('records[].instanceUuid') is not None:
            self.records_instance_uuid = m.get('records[].instanceUuid')
        if m.get('records[].region') is not None:
            self.records_region = m.get('records[].region')
        if m.get('records[].zone') is not None:
            self.records_zone = m.get('records[].zone')
        if m.get('records[].status') is not None:
            self.records_status = m.get('records[].status')
        if m.get('records[].createTime') is not None:
            self.records_create_time = m.get('records[].createTime')
        if m.get('records[].applyTime') is not None:
            self.records_apply_time = m.get('records[].applyTime')
        if m.get('records[].deleted') is not None:
            self.records_deleted = m.get('records[].deleted')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self
