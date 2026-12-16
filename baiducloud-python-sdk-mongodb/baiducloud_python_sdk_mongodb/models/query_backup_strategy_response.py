"""
Request entity for QueryBackupStrategyResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class QueryBackupStrategyResponse(BceResponse):
    """
    QueryBackupStrategyResponse
    """

    def __init__(
        self,
        auto_backup_enable=None,
        preferred_backup_period=None,
        preferred_backup_time=None,
        backup_retention_period=None,
        enable_increment_backup=None,
        backup_method=None,
        incr_backup_retention_period=None,
    ):
        """
        Initialize QueryBackupStrategyResponse response.

        :param auto_backup_enable: 自动备份状态。 [取值参考](/doc/MONGODB/s/7jwvy6oxh#autobackupenable)
        :type auto_backup_enable: str (optional)

        :param preferred_backup_period: preferred_backup_period field
        :type preferred_backup_period: str (optional)

        :param preferred_backup_time: 备份时间。格式为HH:mmZ-HH:mmZ。时间范围限制为1小时
        :type preferred_backup_time: str (optional)

        :param backup_retention_period: 备份保留天数
        :type backup_retention_period: int (optional)

        :param enable_increment_backup: 增量备份是否开启。0：未开启；1：已开启
        :type enable_increment_backup: int (optional)

        :param backup_method: 备份生成方式。
        :type backup_method: str (optional)

        :param incr_backup_retention_period: 表示用于设置增量备份文件保留天数
        :type incr_backup_retention_period: int (optional)
        """
        super().__init__()
        self.auto_backup_enable = auto_backup_enable
        self.preferred_backup_period = preferred_backup_period
        self.preferred_backup_time = preferred_backup_time
        self.backup_retention_period = backup_retention_period
        self.enable_increment_backup = enable_increment_backup
        self.backup_method = backup_method
        self.incr_backup_retention_period = incr_backup_retention_period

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
        if self.auto_backup_enable is not None:
            result['autoBackupEnable'] = self.auto_backup_enable
        if self.preferred_backup_period is not None:
            result['preferredBackupPeriod'] = self.preferred_backup_period
        if self.preferred_backup_time is not None:
            result['preferredBackupTime'] = self.preferred_backup_time
        if self.backup_retention_period is not None:
            result['backupRetentionPeriod'] = self.backup_retention_period
        if self.enable_increment_backup is not None:
            result['enableIncrementBackup'] = self.enable_increment_backup
        if self.backup_method is not None:
            result['backupMethod'] = self.backup_method
        if self.incr_backup_retention_period is not None:
            result['incrBackupRetentionPeriod'] = self.incr_backup_retention_period
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryBackupStrategyResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('autoBackupEnable') is not None:
            self.auto_backup_enable = m.get('autoBackupEnable')
        if m.get('preferredBackupPeriod') is not None:
            self.preferred_backup_period = m.get('preferredBackupPeriod')
        if m.get('preferredBackupTime') is not None:
            self.preferred_backup_time = m.get('preferredBackupTime')
        if m.get('backupRetentionPeriod') is not None:
            self.backup_retention_period = m.get('backupRetentionPeriod')
        if m.get('enableIncrementBackup') is not None:
            self.enable_increment_backup = m.get('enableIncrementBackup')
        if m.get('backupMethod') is not None:
            self.backup_method = m.get('backupMethod')
        if m.get('incrBackupRetentionPeriod') is not None:
            self.incr_backup_retention_period = m.get('incrBackupRetentionPeriod')
        return self
