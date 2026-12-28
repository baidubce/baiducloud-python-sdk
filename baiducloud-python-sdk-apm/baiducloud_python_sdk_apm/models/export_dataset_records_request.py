"""
Request entity for ExportDatasetRecordsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExportDatasetRecordsRequest(AbstractModel):
    """
    Request entity for ExportDatasetRecordsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, export_format, export_count, query=None):
        """
        Initialize ExportDatasetRecordsRequest request entity.

        :param id: 数据集 ID。
        :type id: str (required)

        :param query: 查询语句，支持 BLS 语法。
        :type query: str (optional)

        :param export_format: 下载文件格式。支持 CSV 和 JSONL，区分大小写。
        :type export_format: str (required)

        :param export_count: 需要导出的记录数，取值 1 到 5000。
        :type export_count: int (required)
        """
        super().__init__()
        self.id = id
        self.query = query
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
        if self.id is not None:
            result['id'] = self.id
        if self.query is not None:
            result['query'] = self.query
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
        :rtype: ExportDatasetRecordsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('query') is not None:
            self.query = m.get('query')
        if m.get('exportFormat') is not None:
            self.export_format = m.get('exportFormat')
        if m.get('exportCount') is not None:
            self.export_count = m.get('exportCount')
        return self
