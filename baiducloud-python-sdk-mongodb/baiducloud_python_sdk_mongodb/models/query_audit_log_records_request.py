"""
Request entity for QueryAuditLogRecordsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryAuditLogRecordsRequest(AbstractModel):
    """
    Request entity for QueryAuditLogRecordsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        instance_id,
        start_time,
        end_time,
        limit=None,
        op_type=None,
        database=None,
        collection=None,
        user=None,
        remote_ip=None,
    ):
        """
        Initialize QueryAuditLogRecordsRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param start_time: start_time parameter
        :type start_time: str (required)

        :param end_time: end_time parameter
        :type end_time: str (required)

        :param limit: limit parameter
        :type limit: str (optional)

        :param op_type: op_type parameter
        :type op_type: str (optional)

        :param database: database parameter
        :type database: str (optional)

        :param collection: collection parameter
        :type collection: str (optional)

        :param user: user parameter
        :type user: str (optional)

        :param remote_ip: remote_ip parameter
        :type remote_ip: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.start_time = start_time
        self.end_time = end_time
        self.limit = limit
        self.op_type = op_type
        self.database = database
        self.collection = collection
        self.user = user
        self.remote_ip = remote_ip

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryAuditLogRecordsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('limit') is not None:
            self.limit = m.get('limit')
        if m.get('opType') is not None:
            self.op_type = m.get('opType')
        if m.get('database') is not None:
            self.database = m.get('database')
        if m.get('collection') is not None:
            self.collection = m.get('collection')
        if m.get('user') is not None:
            self.user = m.get('user')
        if m.get('remoteIp') is not None:
            self.remote_ip = m.get('remoteIp')
        return self
