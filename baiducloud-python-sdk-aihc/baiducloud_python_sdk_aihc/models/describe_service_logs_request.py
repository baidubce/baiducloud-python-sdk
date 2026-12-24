"""
Request entity for DescribeServiceLogsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeServiceLogsRequest(AbstractModel):
    """
    Request entity for DescribeServiceLogsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, service_id, instance_id, start_time, end_time, keywords=None, sort=None, max_lines=None, marker=None
    ):
        """
        Initialize DescribeServiceLogsRequest request entity.

        :param service_id: 服务ID
        :type service_id: str (required)

        :param instance_id: 实例ID，即拉取服务pod列表返回的instanceId
        :type instance_id: str (required)

        :param start_time: 日志的起始时间，RFC3339格式，例如：2026-03-20T01:40:35Z
        :type start_time: str (required)

        :param end_time: 日志的结束时间，RFC3339格式，例如：2026-03-27T01:40:35Z。不能早于startTime
        :type end_time: str (required)

        :param keywords: 关键字，在日志原文中匹配。支持*和?通配符，但不能放在开头或结尾；至少包含一个字母或数字
        :type keywords: str (optional)

        :param sort: 按时间排序，asc或desc，默认desc
        :type sort: str (optional)

        :param max_lines: 返回的最大行数，不能为负数；不填、为0或大于100时按100返回
        :type max_lines: int (optional)

        :param marker: marker parameter
        :type marker: str (optional)
        """
        super().__init__()
        self.service_id = service_id
        self.instance_id = instance_id
        self.start_time = start_time
        self.end_time = end_time
        self.keywords = keywords
        self.sort = sort
        self.max_lines = max_lines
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
        if self.service_id is not None:
            result['serviceId'] = self.service_id
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.keywords is not None:
            result['keywords'] = self.keywords
        if self.sort is not None:
            result['sort'] = self.sort
        if self.max_lines is not None:
            result['maxLines'] = self.max_lines
        if self.marker is not None:
            result['marker'] = self.marker
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeServiceLogsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('keywords') is not None:
            self.keywords = m.get('keywords')
        if m.get('sort') is not None:
            self.sort = m.get('sort')
        if m.get('maxLines') is not None:
            self.max_lines = m.get('maxLines')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        return self
