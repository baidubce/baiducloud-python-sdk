"""
Request entity for QueryErrorLogsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryErrorLogsRequest(AbstractModel):
    """
    Request entity for QueryErrorLogsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        instance_id,
        query_error_log_records,
        member_id=None,
        start_time=None,
        end_time=None,
        limit=None,
        marker=None,
    ):
        """
        Initialize QueryErrorLogsRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param query_error_log_records: query_error_log_records parameter
        :type query_error_log_records: str (required)

        :param member_id: member_id parameter
        :type member_id: str (optional)

        :param start_time: start_time parameter
        :type start_time: str (optional)

        :param end_time: end_time parameter
        :type end_time: str (optional)

        :param limit: limit parameter
        :type limit: int (optional)

        :param marker: marker parameter
        :type marker: str (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.query_error_log_records = query_error_log_records
        self.member_id = member_id
        self.start_time = start_time
        self.end_time = end_time
        self.limit = limit
        self.marker = marker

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
        :rtype: QueryErrorLogsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('queryErrorLogRecords') is not None:
            self.query_error_log_records = m.get('queryErrorLogRecords')
        if m.get('memberId') is not None:
            self.member_id = m.get('memberId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('limit') is not None:
            self.limit = m.get('limit')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        return self
