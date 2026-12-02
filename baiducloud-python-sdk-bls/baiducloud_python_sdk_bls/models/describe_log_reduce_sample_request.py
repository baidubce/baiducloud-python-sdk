"""
Request entity for DescribeLogReduceSampleRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeLogReduceSampleRequest(AbstractModel):
    """
    Request entity for DescribeLogReduceSampleRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, pattern=None, pattern_regexp=None, start_date_time=None, end_date_time=None, limit=None):
        """
        Initialize DescribeLogReduceSampleRequest request entity.

        :param id: 日志聚类任务 ID，即创建接口返回的 `result.id`
        :type id: str (required)

        :param pattern: pattern parameter
        :type pattern: str (optional)

        :param pattern_regexp: pattern_regexp parameter
        :type pattern_regexp: str (optional)

        :param start_date_time: start_date_time parameter
        :type start_date_time: str (optional)

        :param end_date_time: end_date_time parameter
        :type end_date_time: str (optional)

        :param limit: 返回的样例条数，默认 20，最大 1000
        :type limit: int (optional)
        """
        super().__init__()
        self.id = id
        self.pattern = pattern
        self.pattern_regexp = pattern_regexp
        self.start_date_time = start_date_time
        self.end_date_time = end_date_time
        self.limit = limit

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
        if self.pattern is not None:
            result['pattern'] = self.pattern
        if self.pattern_regexp is not None:
            result['patternRegexp'] = self.pattern_regexp
        if self.start_date_time is not None:
            result['startDateTime'] = self.start_date_time
        if self.end_date_time is not None:
            result['endDateTime'] = self.end_date_time
        if self.limit is not None:
            result['limit'] = self.limit
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeLogReduceSampleRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('pattern') is not None:
            self.pattern = m.get('pattern')
        if m.get('patternRegexp') is not None:
            self.pattern_regexp = m.get('patternRegexp')
        if m.get('startDateTime') is not None:
            self.start_date_time = m.get('startDateTime')
        if m.get('endDateTime') is not None:
            self.end_date_time = m.get('endDateTime')
        if m.get('limit') is not None:
            self.limit = m.get('limit')
        return self
