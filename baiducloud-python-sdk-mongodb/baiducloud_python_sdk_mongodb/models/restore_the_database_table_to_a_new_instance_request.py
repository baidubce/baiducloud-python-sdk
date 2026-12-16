"""
Request entity for RestoreTheDatabaseTableToANewInstanceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_mongodb.models.table_restore_item import TableRestoreItem


class RestoreTheDatabaseTableToANewInstanceRequest(AbstractModel):
    """
    Request entity for RestoreTheDatabaseTableToANewInstanceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, src_db_instance_id, src_region, table_restore, table_restore_params, restore_time=None, backup_id=None
    ):
        """
        Initialize RestoreTheDatabaseTableToANewInstanceRequest request entity.

        :param src_db_instance_id: 源实例 ID。
        :type src_db_instance_id: str (required)

        :param src_region: 源实例所在地域。
        :type src_region: str (required)

        :param restore_time: 恢复时间点，与 **backupId** 二选一。
        :type restore_time: str (optional)

        :param backup_id: 备份集 ID，与 **restoreTime** 二选一。
        :type backup_id: str (optional)

        :param table_restore: 是否开启库表恢复，固定为 **true**。
        :type table_restore: bool (required)

        :param table_restore_params: 待恢复的数据库或集合信息。
        :type table_restore_params: List[TableRestoreItem] (required)
        """
        super().__init__()
        self.src_db_instance_id = src_db_instance_id
        self.src_region = src_region
        self.restore_time = restore_time
        self.backup_id = backup_id
        self.table_restore = table_restore
        self.table_restore_params = table_restore_params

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
        if self.src_db_instance_id is not None:
            result['srcDbInstanceId'] = self.src_db_instance_id
        if self.src_region is not None:
            result['srcRegion'] = self.src_region
        if self.restore_time is not None:
            result['restoreTime'] = self.restore_time
        if self.backup_id is not None:
            result['backupId'] = self.backup_id
        if self.table_restore is not None:
            result['tableRestore'] = self.table_restore
        if self.table_restore_params is not None:
            result['tableRestoreParams'] = [i.to_dict() for i in self.table_restore_params]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RestoreTheDatabaseTableToANewInstanceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('srcDbInstanceId') is not None:
            self.src_db_instance_id = m.get('srcDbInstanceId')
        if m.get('srcRegion') is not None:
            self.src_region = m.get('srcRegion')
        if m.get('restoreTime') is not None:
            self.restore_time = m.get('restoreTime')
        if m.get('backupId') is not None:
            self.backup_id = m.get('backupId')
        if m.get('tableRestore') is not None:
            self.table_restore = m.get('tableRestore')
        if m.get('tableRestoreParams') is not None:
            self.table_restore_params = [TableRestoreItem().from_dict(i) for i in m.get('tableRestoreParams')]
        return self
