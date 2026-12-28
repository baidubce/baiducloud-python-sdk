"""
Request entity for ExportTrajectoriesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.filter import Filter


class ExportTrajectoriesRequest(AbstractModel):
    """
    Request entity for ExportTrajectoriesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, begin_time, end_time, export_format, export_count, filters=None, order_by=None, order=None):
        """
        Initialize ExportTrajectoriesRequest request entity.

        :param begin_time: 开始时间，UTC时间。
        :type begin_time: str (required)

        :param end_time: 结束时间，UTC时间。
        :type end_time: str (required)

        :param filters: 过滤项列表。
        :type filters: List[Filter] (optional)

        :param order_by: 排序字段，默认值为startTime，可选项为 startTime - 开始时间。
        :type order_by: str (optional)

        :param order: 排序方向为desc(降序) / asc(升序)。
        :type order: str (optional)

        :param export_format: 下载文件格式。支持 CSV 和 JSONL，区分大小写。
        :type export_format: str (required)

        :param export_count: 需要导出的记录数，取值 1 到 5000。
        :type export_count: int (required)
        """
        super().__init__()
        self.begin_time = begin_time
        self.end_time = end_time
        self.filters = filters
        self.order_by = order_by
        self.order = order
        self.export_format = export_format
        self.export_count = export_count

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
        if self.export_format is not None:
            result['exportFormat'] = self.export_format
        if self.export_count is not None:
            result['exportCount'] = self.export_count
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExportTrajectoriesRequest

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
        if m.get('exportFormat') is not None:
            self.export_format = m.get('exportFormat')
        if m.get('exportCount') is not None:
            self.export_count = m.get('exportCount')
        return self
