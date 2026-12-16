"""
BackupModel information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class BackupModel(AbstractModel):
    """
    BackupModel
    """

    def __init__(
        self,
        backup_description=None,
        backup_end_time=None,
        backup_id=None,
        backup_method=None,
        backup_mode=None,
        backup_size=None,
        backup_start_time=None,
        backup_status=None,
        backup_type=None,
    ):
        """
        Initialize BackupModel instance.

        :param backup_description:
        :type backup_description: str (optional)

        :param backup_end_time:
        :type backup_end_time: str (optional)

        :param backup_id:
        :type backup_id: str (optional)

        :param backup_method:
        :type backup_method: str (optional)

        :param backup_mode:
        :type backup_mode: str (optional)

        :param backup_size:
        :type backup_size: int (optional)

        :param backup_start_time:
        :type backup_start_time: str (optional)

        :param backup_status:
        :type backup_status: str (optional)

        :param backup_type:
        :type backup_type: str (optional)
        """
        super().__init__()
        self.backup_description = backup_description
        self.backup_end_time = backup_end_time
        self.backup_id = backup_id
        self.backup_method = backup_method
        self.backup_mode = backup_mode
        self.backup_size = backup_size
        self.backup_start_time = backup_start_time
        self.backup_status = backup_status
        self.backup_type = backup_type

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
        if self.backup_description is not None:
            result['backupDescription'] = self.backup_description
        if self.backup_end_time is not None:
            result['backupEndTime'] = self.backup_end_time
        if self.backup_id is not None:
            result['backupId'] = self.backup_id
        if self.backup_method is not None:
            result['backupMethod'] = self.backup_method
        if self.backup_mode is not None:
            result['backupMode'] = self.backup_mode
        if self.backup_size is not None:
            result['backupSize'] = self.backup_size
        if self.backup_start_time is not None:
            result['backupStartTime'] = self.backup_start_time
        if self.backup_status is not None:
            result['backupStatus'] = self.backup_status
        if self.backup_type is not None:
            result['backupType'] = self.backup_type
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: BackupModel

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('backupDescription') is not None:
            self.backup_description = m.get('backupDescription')
        if m.get('backupEndTime') is not None:
            self.backup_end_time = m.get('backupEndTime')
        if m.get('backupId') is not None:
            self.backup_id = m.get('backupId')
        if m.get('backupMethod') is not None:
            self.backup_method = m.get('backupMethod')
        if m.get('backupMode') is not None:
            self.backup_mode = m.get('backupMode')
        if m.get('backupSize') is not None:
            self.backup_size = m.get('backupSize')
        if m.get('backupStartTime') is not None:
            self.backup_start_time = m.get('backupStartTime')
        if m.get('backupStatus') is not None:
            self.backup_status = m.get('backupStatus')
        if m.get('backupType') is not None:
            self.backup_type = m.get('backupType')
        return self
