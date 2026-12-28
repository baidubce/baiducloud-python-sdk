"""
Request entity for DescribeTrajectoriesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.filter import Filter


class DescribeTrajectoriesRequest(AbstractModel):
    """
    Request entity for DescribeTrajectoriesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, begin_time, end_time, filters=None, order_by=None, order=None, marker=None):
        """
        Initialize DescribeTrajectoriesRequest request entity.

        :param begin_time: 开始时间，UTC时间。
        :type begin_time: str (required)

        :param end_time: 结束时间，UTC时间。
        :type end_time: str (required)

        :param filters: 过滤项列表。
        :type filters: List[Filter] (optional)

        :param order_by: 排序字段，可选项为 startTime - 开始时间。
        :type order_by: str (optional)

        :param order: 排序方向为 desc(降序) / asc(升序)。
        :type order: str (optional)

        :param marker: 翻页游标，首次请求可省略，后续请求原样传入上一页的 nextMarker。
        :type marker: str (optional)
        """
        super().__init__()
        self.begin_time = begin_time
        self.end_time = end_time
        self.filters = filters
        self.order_by = order_by
        self.order = order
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
        if self.begin_time is not None:
            result['beginTime'] = self.begin_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.filters is not None:
            result['filters'] = [i.to_dict() for i in self.filters]
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.order is not None:
            result['order'] = self.order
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
        :rtype: DescribeTrajectoriesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('beginTime') is not None:
            self.begin_time = m.get('beginTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('filters') is not None:
            self.filters = [Filter().from_dict(i) for i in m.get('filters')]
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        return self
