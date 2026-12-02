"""
Request entity for CreateLogReduceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateLogReduceRequest(AbstractModel):
    """
    Request entity for CreateLogReduceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        logstore_name,
        bls_from,
        to,
        project=None,
        log_stream_name=None,
        query=None,
        source_fields=None,
        agg_fields=None,
        params=None,
    ):
        """
        Initialize CreateLogReduceRequest request entity.

        :param project: 日志组名称，默认 `default`
        :type project: str (optional)

        :param logstore_name: 日志集名称
        :type logstore_name: str (required)

        :param log_stream_name: 日志流名称，只支持一个，不传表示不限日志流
        :type log_stream_name: str (optional)

        :param query: query parameter
        :type query: str (optional)

        :param source_fields: source_fields parameter
        :type source_fields: List[str] (optional)

        :param agg_fields: 分组字段，先按取值分组再分别聚类，最多 3 个
        :type agg_fields: List[str] (optional)

        :param bls_from: 起始时间，UTC 时间，ISO8601 格式，例如 `2026-08-26T05:13:38.000Z`，包含起始时间
        :type bls_from: str (required)

        :param to: 结束时间，UTC 时间，ISO8601 格式，不包含结束时间，必须晚于 `from`
        :type to: str (required)

        :param params: params parameter
        :type params: object (optional)
        """
        super().__init__()
        self.project = project
        self.logstore_name = logstore_name
        self.log_stream_name = log_stream_name
        self.query = query
        self.source_fields = source_fields
        self.agg_fields = agg_fields
        self.bls_from = bls_from
        self.to = to
        self.params = params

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
        if self.bls_from is not None:
            result['from'] = self.bls_from
        if self.to is not None:
            result['to'] = self.to
        if self.params is not None:
            result['params'] = self.params
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateLogReduceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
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
        if m.get('from') is not None:
            self.bls_from = m.get('from')
        if m.get('to') is not None:
            self.to = m.get('to')
        if m.get('params') is not None:
            self.params = m.get('params')
        return self
