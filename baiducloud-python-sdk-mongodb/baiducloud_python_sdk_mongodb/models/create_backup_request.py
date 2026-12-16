"""
Request entity for CreateBackupRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateBackupRequest(AbstractModel):
    """
    Request entity for CreateBackupRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, backup_method, backup_description=None):
        """
        Initialize CreateBackupRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param backup_method: 备份方式。[取值参考](/doc/MONGODB/s/7jwvy6oxh#backupmethod)
        :type backup_method: str (required)

        :param backup_description: 备份备注信息
        :type backup_description: str (optional)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.backup_method = backup_method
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
        if self.backup_method is not None:
            result['backupMethod'] = self.backup_method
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
        :rtype: CreateBackupRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('backupMethod') is not None:
            self.backup_method = m.get('backupMethod')
        if m.get('backupDescription') is not None:
            self.backup_description = m.get('backupDescription')
        return self
