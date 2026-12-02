"""
ResultSet information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.log_record_info import LogRecordInfo


class ResultSet(AbstractModel):
    """
    ResultSet
    """

    def __init__(
        self,
        query_type=None,
        columns=None,
        column_types=None,
        rows=None,
        log_records=None,
        tags=None,
        total=None,
        not_accurate=None,
        has_limit=None,
        incomplete=None,
        sample_rate=None,
    ):
        """
        Initialize ResultSet instance.

        :param query_type: 查询类型
        :type query_type: str (optional)

        :param columns: 列名列表
        :type columns: List[str] (optional)

        :param column_types: 列类型列表
        :type column_types: List[str] (optional)

        :param rows: 结果行数据
        :type rows: List[List[object]] (optional)

        :param log_records: 日志记录列表，按行给出原文与元信息
        :type log_records: List[LogRecordInfo] (optional)

        :param tags: 标签列表，仅在有标签时返回
        :type tags: List[Dict[str, str]] (optional)

        :param total: 结果总数，仅部分查询返回
        :type total: int (optional)

        :param not_accurate: 结果是否不精确，例如使用了采样
        :type not_accurate: bool (optional)

        :param has_limit: 是否因为 limit 截断
        :type has_limit: bool (optional)

        :param incomplete: 结果是否不完整
        :type incomplete: bool (optional)

        :param sample_rate: 采样率，仅采样查询返回
        :type sample_rate: float (optional)
        """
        super().__init__()
        self.query_type = query_type
        self.columns = columns
        self.column_types = column_types
        self.rows = rows
        self.log_records = log_records
        self.tags = tags
        self.total = total
        self.not_accurate = not_accurate
        self.has_limit = has_limit
        self.incomplete = incomplete
        self.sample_rate = sample_rate

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.query_type is not None:
            result['queryType'] = self.query_type
        if self.columns is not None:
            result['columns'] = self.columns
        if self.column_types is not None:
            result['columnTypes'] = self.column_types
        if self.rows is not None:
            result['rows'] = self.rows
        if self.log_records is not None:
            result['logRecords'] = [i.to_dict() for i in self.log_records]
        if self.tags is not None:
            result['tags'] = self.tags

        if self.total is not None:
            result['total'] = self.total
        if self.not_accurate is not None:
            result['notAccurate'] = self.not_accurate
        if self.has_limit is not None:
            result['hasLimit'] = self.has_limit
        if self.incomplete is not None:
            result['incomplete'] = self.incomplete
        if self.sample_rate is not None:
            result['sampleRate'] = self.sample_rate
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ResultSet

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('queryType') is not None:
            self.query_type = m.get('queryType')
        if m.get('columns') is not None:
            self.columns = m.get('columns')
        if m.get('columnTypes') is not None:
            self.column_types = m.get('columnTypes')
        if m.get('rows') is not None:
            self.rows = m.get('rows')
        if m.get('logRecords') is not None:
            self.log_records = [LogRecordInfo().from_dict(i) for i in m.get('logRecords')]
        if m.get('tags') is not None:
            self.tags = m.get('tags')

        if m.get('total') is not None:
            self.total = m.get('total')
        if m.get('notAccurate') is not None:
            self.not_accurate = m.get('notAccurate')
        if m.get('hasLimit') is not None:
            self.has_limit = m.get('hasLimit')
        if m.get('incomplete') is not None:
            self.incomplete = m.get('incomplete')
        if m.get('sampleRate') is not None:
            self.sample_rate = m.get('sampleRate')
        return self
