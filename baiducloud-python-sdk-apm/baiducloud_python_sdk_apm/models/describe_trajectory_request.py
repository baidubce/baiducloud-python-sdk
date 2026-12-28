"""
Request entity for DescribeTrajectoryRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeTrajectoryRequest(AbstractModel):
    """
    Request entity for DescribeTrajectoryRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, start_time, trace_id):
        """
        Initialize DescribeTrajectoryRequest request entity.

        :param start_time: 轨迹开始时间，使用 UTC 时间，精确到毫秒。
        :type start_time: str (required)

        :param trace_id: 轨迹ID。
        :type trace_id: str (required)
        """
        super().__init__()
        self.start_time = start_time
        self.trace_id = trace_id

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
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeTrajectoryRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        return self
