"""
Request entity for ShutDownTheAuditLogServiceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ShutDownTheAuditLogServiceRequest(AbstractModel):
    """
    Request entity for ShutDownTheAuditLogServiceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, type=None, db_instance_id=None):
        """
        Initialize ShutDownTheAuditLogServiceRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param type: 日志类型。
        :type type: str (optional)

        :param db_instance_id: 数据库实例 ID。
        :type db_instance_id: str (optional)

        """
        super().__init__()
        self.instance_id = instance_id
        self.type = type
        self.db_instance_id = db_instance_id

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
        if self.db_instance_id is not None:
            result['dbInstanceId'] = self.db_instance_id
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ShutDownTheAuditLogServiceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        return self
