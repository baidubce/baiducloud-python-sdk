"""
Request entity for ChangeBackupNotesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ChangeBackupNotesRequest(AbstractModel):
    """
    Request entity for ChangeBackupNotesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, backup_id, backup_description):
        """
        Initialize ChangeBackupNotesRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param backup_id: backup_id parameter
        :type backup_id: str (required)

        :param backup_description: 备份备注
        :type backup_description: str (required)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.backup_id = backup_id
        self.backup_description = backup_description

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
        if self.backup_description is not None:
            result['backupDescription'] = self.backup_description
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ChangeBackupNotesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('backupId') is not None:
            self.backup_id = m.get('backupId')
        if m.get('backupDescription') is not None:
            self.backup_description = m.get('backupDescription')
        return self
