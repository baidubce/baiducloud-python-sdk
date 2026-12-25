"""
Request entity for CreateMigrationFromListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cloudflow.models.list_source_config import ListSourceConfig
from baiducloud_python_sdk_cloudflow.models.destination_config import DestinationConfig
from baiducloud_python_sdk_cloudflow.models.performance_setting import PerformanceSetting
from baiducloud_python_sdk_cloudflow.models.migration_type import MigrationType
from baiducloud_python_sdk_cloudflow.models.daily_schedule import DailySchedule
from baiducloud_python_sdk_cloudflow.models.validation_method_config import ValidationMethodConfig


class CreateMigrationFromListRequest(AbstractModel):
    """
    Request entity for CreateMigrationFromListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        name,
        strategy,
        source_config,
        destination_config,
        migration_type,
        migration_mode,
        schedule_start_time=None,
        qps=None,
        performance_setting=None,
        daily_schedule=None,
        validation_method_config=None,
        report_location=None,
        agent_name=None,
    ):
        """
        Initialize CreateMigrationFromListRequest request entity.

        :param name: 任务名称
        :type name: str (required)

        :param schedule_start_time: schedule_start_time parameter
        :type schedule_start_time: int (optional)

        :param strategy: 迁移策略，取值见 [MigrationStrategy](models.md#migrationstrategy) 枚举
        :type strategy: str (required)

        :param source_config: source_config parameter
        :type source_config: ListSourceConfig (required)

        :param destination_config: destination_config parameter
        :type destination_config: DestinationConfig (required)

        :param qps: 全局QPS限制
        :type qps: int (optional)

        :param performance_setting: 分时段性能配置列表
        :type performance_setting: List[PerformanceSetting] (optional)

        :param migration_type: migration_type parameter
        :type migration_type: MigrationType (required)

        :param migration_mode: 迁移方式，取值见 [MigrationMode](models.md#migrationmode) 枚举
        :type migration_mode: str (required)

        :param daily_schedule: daily_schedule parameter
        :type daily_schedule: DailySchedule (optional)

        :param validation_method_config: validation_method_config parameter
        :type validation_method_config: ValidationMethodConfig (optional)

        :param report_location: 迁移报告输出位置（目标端前缀）
        :type report_location: str (optional)

        :param agent_name: agent_name parameter
        :type agent_name: str (optional)
        """
        super().__init__()
        self.name = name
        self.schedule_start_time = schedule_start_time
        self.strategy = strategy
        self.source_config = source_config
        self.destination_config = destination_config
        self.qps = qps
        self.performance_setting = performance_setting
        self.migration_type = migration_type
        self.migration_mode = migration_mode
        self.daily_schedule = daily_schedule
        self.validation_method_config = validation_method_config
        self.report_location = report_location
        self.agent_name = agent_name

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
        if self.name is not None:
            result['name'] = self.name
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
        if self.migration_type is not None:
            result['migrationType'] = self.migration_type.to_dict()
        if self.migration_mode is not None:
            result['migrationMode'] = self.migration_mode
        if self.daily_schedule is not None:
            result['dailySchedule'] = self.daily_schedule.to_dict()
        if self.validation_method_config is not None:
            result['validationMethodConfig'] = self.validation_method_config.to_dict()
        if self.report_location is not None:
            result['reportLocation'] = self.report_location
        if self.agent_name is not None:
            result['agentName'] = self.agent_name
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateMigrationFromListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('scheduleStartTime') is not None:
            self.schedule_start_time = m.get('scheduleStartTime')
        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')
        if m.get('sourceConfig') is not None:
            self.source_config = ListSourceConfig().from_dict(m.get('sourceConfig'))
        if m.get('destinationConfig') is not None:
            self.destination_config = DestinationConfig().from_dict(m.get('destinationConfig'))
        if m.get('qps') is not None:
            self.qps = m.get('qps')
        if m.get('performanceSetting') is not None:
            self.performance_setting = [PerformanceSetting().from_dict(i) for i in m.get('performanceSetting')]
        if m.get('migrationType') is not None:
            self.migration_type = MigrationType().from_dict(m.get('migrationType'))
        if m.get('migrationMode') is not None:
            self.migration_mode = m.get('migrationMode')
        if m.get('dailySchedule') is not None:
            self.daily_schedule = DailySchedule().from_dict(m.get('dailySchedule'))
        if m.get('validationMethodConfig') is not None:
            self.validation_method_config = ValidationMethodConfig().from_dict(m.get('validationMethodConfig'))
        if m.get('reportLocation') is not None:
            self.report_location = m.get('reportLocation')
        if m.get('agentName') is not None:
            self.agent_name = m.get('agentName')
        return self
