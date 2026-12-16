"""
Request entity for QueryTheListOfRunningLogsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_mongodb.models.log_file import LogFile


class QueryTheListOfRunningLogsResponse(BceResponse):
    """
    QueryTheListOfRunningLogsResponse
    """

    def __init__(self, logs=None):
        """
        Initialize QueryTheListOfRunningLogsResponse response.

        :param logs: 由运行日志文件组成的数组
        :type logs: List[LogFile] (optional)
        """
        super().__init__()
        self.logs = logs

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
        if self.logs is not None:
            result['logs'] = [i.to_dict() for i in self.logs]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryTheListOfRunningLogsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('logs') is not None:
            self.logs = [LogFile().from_dict(i) for i in m.get('logs')]
        return self
