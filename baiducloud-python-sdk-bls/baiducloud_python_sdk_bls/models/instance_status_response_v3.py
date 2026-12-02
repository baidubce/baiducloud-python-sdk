"""
InstanceStatusResponseV3 information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.tag import Tag


class InstanceStatusResponseV3(AbstractModel):
    """
    InstanceStatusResponseV3
    """

    def __init__(
        self,
        instance_id=None,
        instance_name=None,
        ip=None,
        status=None,
        agent_version=None,
        creation_date_time=None,
        updated_time=None,
        is_available_for_new_config=None,
        groups=None,
        tags=None,
        bytes_written=None,
        errors=None,
    ):
        """
        Initialize InstanceStatusResponseV3 instance.

        :param instance_id: 主机 ID
        :type instance_id: str (optional)

        :param instance_name: 主机名
        :type instance_name: str (optional)

        :param ip: 主机 IP
        :type ip: str (optional)

        :param status: status attribute
        :type status: str (optional)

        :param agent_version: 采集器版本
        :type agent_version: str (optional)

        :param creation_date_time: 主机创建时间。本接口不赋值，因 `omitempty` 不返回
        :type creation_date_time: datetime (optional)

        :param updated_time: 主机更新时间，RFC3339 格式。零值因 `omitempty` 不返回
        :type updated_time: datetime (optional)

        :param is_available_for_new_config: 是否可用于新配置。本接口固定返回 `false`
        :type is_available_for_new_config: bool (optional)

        :param groups: 主机所属主机组名称，多个组由服务端拼接成一个字符串。无主机组时为空串
        :type groups: str (optional)

        :param tags: 主机标签。本接口不赋值，因 `omitempty` 不返回
        :type tags: List[Tag] (optional)

        :param bytes_written: 该主机在此任务上已采集的字节数。无指标时为 0
        :type bytes_written: int (optional)

        :param errors: errors attribute
        :type errors: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.instance_name = instance_name
        self.ip = ip
        self.status = status
        self.agent_version = agent_version
        self.creation_date_time = creation_date_time
        self.updated_time = updated_time
        self.is_available_for_new_config = is_available_for_new_config
        self.groups = groups
        self.tags = tags
        self.bytes_written = bytes_written
        self.errors = errors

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
        if self.instance_id is not None:
            result['instanceID'] = self.instance_id
        if self.instance_name is not None:
            result['instanceName'] = self.instance_name
        if self.ip is not None:
            result['ip'] = self.ip
        if self.status is not None:
            result['status'] = self.status
        if self.agent_version is not None:
            result['agentVersion'] = self.agent_version
        if self.creation_date_time is not None:
            result['creationDateTime'] = self.creation_date_time
        if self.updated_time is not None:
            result['updatedTime'] = self.updated_time
        if self.is_available_for_new_config is not None:
            result['isAvailableForNewConfig'] = self.is_available_for_new_config
        if self.groups is not None:
            result['groups'] = self.groups
        if self.tags is not None:
            result['tags'] = [i.to_dict() for i in self.tags]
        if self.bytes_written is not None:
            result['bytesWritten'] = self.bytes_written
        if self.errors is not None:
            result['errors'] = self.errors
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstanceStatusResponseV3

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceID') is not None:
            self.instance_id = m.get('instanceID')
        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')
        if m.get('ip') is not None:
            self.ip = m.get('ip')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('agentVersion') is not None:
            self.agent_version = m.get('agentVersion')
        if m.get('creationDateTime') is not None:
            self.creation_date_time = m.get('creationDateTime')
        if m.get('updatedTime') is not None:
            self.updated_time = m.get('updatedTime')
        if m.get('isAvailableForNewConfig') is not None:
            self.is_available_for_new_config = m.get('isAvailableForNewConfig')
        if m.get('groups') is not None:
            self.groups = m.get('groups')
        if m.get('tags') is not None:
            self.tags = [Tag().from_dict(i) for i in m.get('tags')]
        if m.get('bytesWritten') is not None:
            self.bytes_written = m.get('bytesWritten')
        if m.get('errors') is not None:
            self.errors = m.get('errors')
        return self
