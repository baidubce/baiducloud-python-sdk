"""
Request entity for QueryTheListOfRunningLogsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryTheListOfRunningLogsRequest(AbstractModel):
    """
    Request entity for QueryTheListOfRunningLogsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, db_instance_id, member_id, type, start_time, end_time):
        """
        Initialize QueryTheListOfRunningLogsRequest request entity.

        :param db_instance_id: db_instance_id parameter
        :type db_instance_id: str (required)

        :param member_id: member_id parameter
        :type member_id: str (required)

        :param type: type parameter
        :type type: str (required)

        :param start_time: start_time parameter
        :type start_time: str (required)

        :param end_time: end_time parameter
        :type end_time: str (required)
        """
        super().__init__()
        self.db_instance_id = db_instance_id
        self.member_id = member_id
        self.type = type
        self.start_time = start_time
        self.end_time = end_time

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
        :rtype: QueryTheListOfRunningLogsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dbInstanceId') is not None:
            self.db_instance_id = m.get('dbInstanceId')
        if m.get('memberId') is not None:
            self.member_id = m.get('memberId')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        return self
