"""
MigrationType information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class MigrationType(AbstractModel):
    """
    MigrationType
    """

    def __init__(self, type=None, increase_scan_interval_in_hours=None, increase_times=None):
        """
        Initialize MigrationType instance.

        :param type: 迁移类型，取值见 [MigrationTypeValue](#migrationtypevalue) 枚举
        :type type: str (optional)

        :param increase_scan_interval_in_hours: 增量扫描间隔（小时）。仅增量迁移时有效
        :type increase_scan_interval_in_hours: int (optional)

        :param increase_times: 增量迁移次数。0表示不限次数
        :type increase_times: int (optional)
        """
        super().__init__()
        self.type = type
        self.increase_scan_interval_in_hours = increase_scan_interval_in_hours
        self.increase_times = increase_times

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
        if self.type is not None:
            result['type'] = self.type
        if self.increase_scan_interval_in_hours is not None:
            result['increaseScanIntervalInHours'] = self.increase_scan_interval_in_hours
        if self.increase_times is not None:
            result['increaseTimes'] = self.increase_times
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MigrationType

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('increaseScanIntervalInHours') is not None:
            self.increase_scan_interval_in_hours = m.get('increaseScanIntervalInHours')
        if m.get('increaseTimes') is not None:
            self.increase_times = m.get('increaseTimes')
        return self
