"""
TaskStatus information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.tag import Tag


class TaskStatus(AbstractModel):
    """
    TaskStatus
    """

    def __init__(
        self,
        id=None,
        name=None,
        type=None,
        creation_date_time=None,
        update_date_time=None,
        status=None,
        task_status=None,
        agent_status=None,
        host_count=None,
        dest_config=None,
        error_message=None,
        task_version=None,
        tags=None,
        creator=None,
        log_store_status=None,
    ):
        """
        Initialize TaskStatus instance.

        :param id: 任务 ID
        :type id: str (optional)

        :param name: 任务名称
        :type name: str (optional)

        :param type: 任务类型。未指定时服务端按 `Log` 创建
        :type type: str (optional)

        :param creation_date_time: 创建时间，RFC3339 格式，例如 `2022-12-05T14:24:29Z`
        :type creation_date_time: datetime (optional)

        :param update_date_time: 更新时间，RFC3339 格式
        :type update_date_time: datetime (optional)

        :param status: status attribute
        :type status: str (optional)

        :param task_status: 任务本身状态，取值为 `Running`、`Paused`、`Stopped`
        :type task_status: str (optional)

        :param agent_status: 关联采集器的状态。无记录时返回 `Running`；映射异常时为 `Abnormal`
        :type agent_status: str (optional)

        :param host_count: 绑定的主机数量。统计失败时为 0
        :type host_count: int (optional)

        :param dest_config: 任务投递配置，字段由采集器定义。常见字段见 [DestConfig](#DestConfig)
        :type dest_config: object (optional)

        :param error_message: 异常原因。当前列表接口固定返回空串
        :type error_message: str (optional)

        :param task_version: 任务配置版本
        :type task_version: str (optional)

        :param tags: 任务绑定的标签。无标签时可能为 `null`
        :type tags: List[Tag] (optional)

        :param creator: 创建者。配置中未记录时为空串
        :type creator: str (optional)

        :param log_store_status: 投递目标为 BLS 日志集时，该日志集的状态。非 BLS 投递或查询失败时为空串
        :type log_store_status: str (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.type = type
        self.creation_date_time = creation_date_time
        self.update_date_time = update_date_time
        self.status = status
        self.task_status = task_status
        self.agent_status = agent_status
        self.host_count = host_count
        self.dest_config = dest_config
        self.error_message = error_message
        self.task_version = task_version
        self.tags = tags
        self.creator = creator
        self.log_store_status = log_store_status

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
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.type is not None:
            result['type'] = self.type
        if self.creation_date_time is not None:
            result['creationDateTime'] = self.creation_date_time
        if self.update_date_time is not None:
            result['updateDateTime'] = self.update_date_time
        if self.status is not None:
            result['status'] = self.status
        if self.task_status is not None:
            result['taskStatus'] = self.task_status
        if self.agent_status is not None:
            result['agentStatus'] = self.agent_status
        if self.host_count is not None:
            result['hostCount'] = self.host_count
        if self.dest_config is not None:
            result['destConfig'] = self.dest_config
        if self.error_message is not None:
            result['errorMessage'] = self.error_message
        if self.task_version is not None:
            result['taskVersion'] = self.task_version
        if self.tags is not None:
            result['tags'] = [i.to_dict() for i in self.tags]
        if self.creator is not None:
            result['creator'] = self.creator
        if self.log_store_status is not None:
            result['logStoreStatus'] = self.log_store_status
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TaskStatus

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('creationDateTime') is not None:
            self.creation_date_time = m.get('creationDateTime')
        if m.get('updateDateTime') is not None:
            self.update_date_time = m.get('updateDateTime')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('taskStatus') is not None:
            self.task_status = m.get('taskStatus')
        if m.get('agentStatus') is not None:
            self.agent_status = m.get('agentStatus')
        if m.get('hostCount') is not None:
            self.host_count = m.get('hostCount')
        if m.get('destConfig') is not None:
            self.dest_config = m.get('destConfig')
        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')
        if m.get('taskVersion') is not None:
            self.task_version = m.get('taskVersion')
        if m.get('tags') is not None:
            self.tags = [Tag().from_dict(i) for i in m.get('tags')]
        if m.get('creator') is not None:
            self.creator = m.get('creator')
        if m.get('logStoreStatus') is not None:
            self.log_store_status = m.get('logStoreStatus')
        return self
