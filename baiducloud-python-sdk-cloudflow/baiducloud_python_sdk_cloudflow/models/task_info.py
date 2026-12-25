"""
TaskInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cloudflow.models.source_config_info import SourceConfigInfo

from baiducloud_python_sdk_cloudflow.models.destination_config_info import DestinationConfigInfo

from baiducloud_python_sdk_cloudflow.models.performance_setting import PerformanceSetting

from baiducloud_python_sdk_cloudflow.models.migration_type import MigrationType

from baiducloud_python_sdk_cloudflow.models.daily_schedule import DailySchedule

from baiducloud_python_sdk_cloudflow.models.validation_result import ValidationResult

from baiducloud_python_sdk_cloudflow.models.validation_method_config import ValidationMethodConfig


class TaskInfo(AbstractModel):
    """
    TaskInfo
    """

    def __init__(
        self,
        task_id=None,
        name=None,
        running_status=None,
        schedule_start_time=None,
        strategy=None,
        source_config=None,
        destination_config=None,
        qps=None,
        performance_setting=None,
        not_include_content=None,
        migration_type=None,
        migration_mode=None,
        mig_mode=None,
        daily_schedule=None,
        create_time=None,
        task_start_time=None,
        update_time=None,
        finished_count=None,
        failed_count=None,
        finished_bytes=None,
        total_count=None,
        total_bytes=None,
        validation_result=None,
        validation_method_config=None,
        agent_name=None,
        agent_assign_pending=None,
    ):
        """
        Initialize TaskInfo instance.

        :param task_id: 任务ID
        :type task_id: str (optional)

        :param name: 任务名称
        :type name: str (optional)

        :param running_status: 运行状态，取值见 [RunningStatus](#runningstatus) 枚举
        :type running_status: str (optional)

        :param schedule_start_time: 计划开始时间（Unix时间戳，秒）
        :type schedule_start_time: int (optional)

        :param strategy: 迁移策略，取值见 [MigrationStrategy](#migrationstrategy) 枚举
        :type strategy: str (optional)

        :param source_config: source_config attribute
        :type source_config: SourceConfigInfo (optional)

        :param destination_config: destination_config attribute
        :type destination_config: DestinationConfigInfo (optional)

        :param qps: 全局QPS限制
        :type qps: int (optional)

        :param performance_setting: 分时段性能配置
        :type performance_setting: List[PerformanceSetting] (optional)

        :param not_include_content: 排除关键字列表
        :type not_include_content: List[str] (optional)

        :param migration_type: migration_type attribute
        :type migration_type: MigrationType (optional)

        :param migration_mode: 迁移方式，取值见 [MigrationMode](#migrationmode) 枚举
        :type migration_mode: str (optional)

        :param mig_mode: 迁移方式（已废弃，与 migrationMode 值相同，仅为兼容旧客户端保留，请使用 migrationMode）
        :type mig_mode: str (optional)

        :param daily_schedule: daily_schedule attribute
        :type daily_schedule: DailySchedule (optional)

        :param create_time: 创建时间（Unix时间戳，秒）
        :type create_time: int (optional)

        :param task_start_time: 任务开始时间（Unix时间戳，秒）
        :type task_start_time: int (optional)

        :param update_time: 最后更新时间（Unix时间戳，秒）
        :type update_time: int (optional)

        :param finished_count: 已完成对象数
        :type finished_count: int (optional)

        :param failed_count: 失败对象数
        :type failed_count: int (optional)

        :param finished_bytes: 已完成字节数
        :type finished_bytes: int (optional)

        :param total_count: 总对象数
        :type total_count: int (optional)

        :param total_bytes: 总字节数
        :type total_bytes: int (optional)

        :param validation_result: validation_result attribute
        :type validation_result: ValidationResult (optional)

        :param validation_method_config: validation_method_config attribute
        :type validation_method_config: ValidationMethodConfig (optional)

        :param agent_name: 持有该任务的具名 Cloudflow Agent 名称。任务不归具名 Agent 时不返回
        :type agent_name: str (optional)

        :param agent_assign_pending: 为 `true` 表示任务正在等待分配给该用户的具名 Agent，此时不返回 `agentName`。其余情况不返回
        :type agent_assign_pending: bool (optional)
        """
        super().__init__()
        self.task_id = task_id
        self.name = name
        self.running_status = running_status
        self.schedule_start_time = schedule_start_time
        self.strategy = strategy
        self.source_config = source_config
        self.destination_config = destination_config
        self.qps = qps
        self.performance_setting = performance_setting
        self.not_include_content = not_include_content
        self.migration_type = migration_type
        self.migration_mode = migration_mode
        self.mig_mode = mig_mode
        self.daily_schedule = daily_schedule
        self.create_time = create_time
        self.task_start_time = task_start_time
        self.update_time = update_time
        self.finished_count = finished_count
        self.failed_count = failed_count
        self.finished_bytes = finished_bytes
        self.total_count = total_count
        self.total_bytes = total_bytes
        self.validation_result = validation_result
        self.validation_method_config = validation_method_config
        self.agent_name = agent_name
        self.agent_assign_pending = agent_assign_pending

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
        if self.task_id is not None:
            result['taskID'] = self.task_id
        if self.name is not None:
            result['name'] = self.name
        if self.running_status is not None:
            result['runningStatus'] = self.running_status
        if self.schedule_start_time is not None:
            result['scheduleStartTime'] = self.schedule_start_time
        if self.strategy is not None:
            result['strategy'] = self.strategy
        if self.source_config is not None:
            result['sourceConfig'] = self.source_config.to_dict()
        if self.destination_config is not None:
            result['destinationConfig'] = self.destination_config.to_dict()
        if self.qps is not None:
            result['qps'] = self.qps
        if self.performance_setting is not None:
            result['performanceSetting'] = [i.to_dict() for i in self.performance_setting]
        if self.not_include_content is not None:
            result['notIncludeContent'] = self.not_include_content
        if self.migration_type is not None:
            result['migrationType'] = self.migration_type.to_dict()
        if self.migration_mode is not None:
            result['migrationMode'] = self.migration_mode
        if self.mig_mode is not None:
            result['migMode'] = self.mig_mode
        if self.daily_schedule is not None:
            result['dailySchedule'] = self.daily_schedule.to_dict()
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.task_start_time is not None:
            result['taskStartTime'] = self.task_start_time
        if self.update_time is not None:
            result['updateTime'] = self.update_time
        if self.finished_count is not None:
            result['finishedCount'] = self.finished_count
        if self.failed_count is not None:
            result['failedCount'] = self.failed_count
        if self.finished_bytes is not None:
            result['finishedBytes'] = self.finished_bytes
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.total_bytes is not None:
            result['totalBytes'] = self.total_bytes
        if self.validation_result is not None:
            result['validationResult'] = self.validation_result.to_dict()
        if self.validation_method_config is not None:
            result['validationMethodConfig'] = self.validation_method_config.to_dict()
        if self.agent_name is not None:
            result['agentName'] = self.agent_name
        if self.agent_assign_pending is not None:
            result['agentAssignPending'] = self.agent_assign_pending
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TaskInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('taskID') is not None:
            self.task_id = m.get('taskID')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('runningStatus') is not None:
            self.running_status = m.get('runningStatus')
        if m.get('scheduleStartTime') is not None:
            self.schedule_start_time = m.get('scheduleStartTime')
        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')
        if m.get('sourceConfig') is not None:
            self.source_config = SourceConfigInfo().from_dict(m.get('sourceConfig'))
        if m.get('destinationConfig') is not None:
            self.destination_config = DestinationConfigInfo().from_dict(m.get('destinationConfig'))
        if m.get('qps') is not None:
            self.qps = m.get('qps')
        if m.get('performanceSetting') is not None:
            self.performance_setting = [PerformanceSetting().from_dict(i) for i in m.get('performanceSetting')]
        if m.get('notIncludeContent') is not None:
            self.not_include_content = m.get('notIncludeContent')
        if m.get('migrationType') is not None:
            self.migration_type = MigrationType().from_dict(m.get('migrationType'))
        if m.get('migrationMode') is not None:
            self.migration_mode = m.get('migrationMode')
        if m.get('migMode') is not None:
            self.mig_mode = m.get('migMode')
        if m.get('dailySchedule') is not None:
            self.daily_schedule = DailySchedule().from_dict(m.get('dailySchedule'))
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('taskStartTime') is not None:
            self.task_start_time = m.get('taskStartTime')
        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')
        if m.get('finishedCount') is not None:
            self.finished_count = m.get('finishedCount')
        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')
        if m.get('finishedBytes') is not None:
            self.finished_bytes = m.get('finishedBytes')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('totalBytes') is not None:
            self.total_bytes = m.get('totalBytes')
        if m.get('validationResult') is not None:
            self.validation_result = ValidationResult().from_dict(m.get('validationResult'))
        if m.get('validationMethodConfig') is not None:
            self.validation_method_config = ValidationMethodConfig().from_dict(m.get('validationMethodConfig'))
        if m.get('agentName') is not None:
            self.agent_name = m.get('agentName')
        if m.get('agentAssignPending') is not None:
            self.agent_assign_pending = m.get('agentAssignPending')
        return self
