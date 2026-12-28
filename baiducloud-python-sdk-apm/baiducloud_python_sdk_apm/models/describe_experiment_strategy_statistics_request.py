"""
Request entity for DescribeExperimentStrategyStatisticsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeExperimentStrategyStatisticsRequest(AbstractModel):
    """
    Request entity for DescribeExperimentStrategyStatisticsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, begin_timestamp, end_timestamp):
        """
        Initialize DescribeExperimentStrategyStatisticsRequest request entity.

        :param id: 实验策略 ID。
        :type id: str (required)

        :param begin_timestamp: 筛选开始时间，UTC时间。
        :type begin_timestamp: str (required)

        :param end_timestamp: 筛选结束时间，UTC时间。
        :type end_timestamp: str (required)
        """
        super().__init__()
        self.id = id
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp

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
        if self.id is not None:
            result['id'] = self.id
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeExperimentStrategyStatisticsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        return self
