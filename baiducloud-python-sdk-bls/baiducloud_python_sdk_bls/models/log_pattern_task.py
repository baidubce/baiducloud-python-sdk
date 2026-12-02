"""
LogPatternTask information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class LogPatternTask(AbstractModel):
    """
    LogPatternTask
    """

    def __init__(
        self,
        id=None,
        project=None,
        logstore_name=None,
        log_stream_name=None,
        query=None,
        source_fields=None,
        agg_fields=None,
        train_rows=None,
        status=None,
        error_code=None,
        error_msg=None,
        start_time=None,
        end_time=None,
        create_time=None,
        update_time=None,
        bls_from=None,
        to=None,
    ):
        """
        Initialize LogPatternTask instance.

        :param id: 任务 ID，与创建接口返回的 `result.id` 一致
        :type id: str (optional)

        :param project: 日志组名称
        :type project: str (optional)

        :param logstore_name: 日志集名称
        :type logstore_name: str (optional)

        :param log_stream_name: 日志流名称；不限日志流时不返回该字段
        :type log_stream_name: str (optional)

        :param query: 检索语句
        :type query: str (optional)

        :param source_fields: 参与聚类的字段
        :type source_fields: List[str] (optional)

        :param agg_fields: 分组字段
        :type agg_fields: List[str] (optional)

        :param train_rows: 实际参与训练的采样行数
        :type train_rows: int (optional)

        :param status: 任务状态：`0` 训练中、`1` 成功、`2` 失败。接口顶层的 `status` 是该值的字符串形式
        :type status: int (optional)

        :param error_code: 失败错误码，仅失败时返回
        :type error_code: str (optional)

        :param error_msg: 失败原因，仅失败时返回
        :type error_msg: str (optional)

        :param start_time: 任务开始时间（毫秒时间戳）
        :type start_time: int (optional)

        :param end_time: 任务结束时间（毫秒时间戳）
        :type end_time: int (optional)

        :param create_time: 任务创建时间（毫秒时间戳）
        :type create_time: int (optional)

        :param update_time: 任务更新时间（毫秒时间戳）
        :type update_time: int (optional)

        :param bls_from: 聚类查询起始时间，UTC 时间，ISO8601 格式
        :type bls_from: str (optional)

        :param to: 聚类查询结束时间，UTC 时间，ISO8601 格式
        :type to: str (optional)
        """
        super().__init__()
        self.id = id
        self.project = project
        self.logstore_name = logstore_name
        self.log_stream_name = log_stream_name
        self.query = query
        self.source_fields = source_fields
        self.agg_fields = agg_fields
        self.train_rows = train_rows
        self.status = status
        self.error_code = error_code
        self.error_msg = error_msg
        self.start_time = start_time
        self.end_time = end_time
        self.create_time = create_time
        self.update_time = update_time
        self.bls_from = bls_from
        self.to = to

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
        if self.id is not None:
            result['id'] = self.id
        if self.project is not None:
            result['project'] = self.project
        if self.logstore_name is not None:
            result['logstoreName'] = self.logstore_name
        if self.log_stream_name is not None:
            result['logStreamName'] = self.log_stream_name
        if self.query is not None:
            result['query'] = self.query
        if self.source_fields is not None:
            result['sourceFields'] = self.source_fields
        if self.agg_fields is not None:
            result['aggFields'] = self.agg_fields
        if self.train_rows is not None:
            result['trainRows'] = self.train_rows
        if self.status is not None:
            result['status'] = self.status
        if self.error_code is not None:
            result['errorCode'] = self.error_code
        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.update_time is not None:
            result['updateTime'] = self.update_time
        if self.bls_from is not None:
            result['from'] = self.bls_from
        if self.to is not None:
            result['to'] = self.to
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: LogPatternTask

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('project') is not None:
            self.project = m.get('project')
        if m.get('logstoreName') is not None:
            self.logstore_name = m.get('logstoreName')
        if m.get('logStreamName') is not None:
            self.log_stream_name = m.get('logStreamName')
        if m.get('query') is not None:
            self.query = m.get('query')
        if m.get('sourceFields') is not None:
            self.source_fields = m.get('sourceFields')
        if m.get('aggFields') is not None:
            self.agg_fields = m.get('aggFields')
        if m.get('trainRows') is not None:
            self.train_rows = m.get('trainRows')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')
        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')
        if m.get('from') is not None:
            self.bls_from = m.get('from')
        if m.get('to') is not None:
            self.to = m.get('to')
        return self
