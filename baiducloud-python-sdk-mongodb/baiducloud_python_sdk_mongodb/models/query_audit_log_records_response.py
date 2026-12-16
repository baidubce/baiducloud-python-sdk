"""
Request entity for QueryAuditLogRecordsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class QueryAuditLogRecordsResponse(BceResponse):
    """
    QueryAuditLogRecordsResponse
    """

    def __init__(
        self,
        logs=None,
        logs_op_name=None,
        logs_db_name=None,
        logs_coll_name=None,
        logs_user_name=None,
        logs_op_detail=None,
        logs_remote_ip=None,
        logs_op_time=None,
        column_statistics=None,
    ):
        """
        Initialize QueryAuditLogRecordsResponse response.

        :param logs: 审计日志记录列表
        :type logs: List[str] (optional)

        :param logs_op_name: 操作名称
        :type logs_op_name: str (optional)

        :param logs_db_name: 数据库名称
        :type logs_db_name: str (optional)

        :param logs_coll_name: 集合名称
        :type logs_coll_name: str (optional)

        :param logs_user_name: 操作用户名
        :type logs_user_name: str (optional)

        :param logs_op_detail: 操作详情
        :type logs_op_detail: str (optional)

        :param logs_remote_ip: 来源 IP
        :type logs_remote_ip: str (optional)

        :param logs_op_time: 操作时间
        :type logs_op_time: str (optional)

        :param column_statistics: 列统计数据（用于前端筛选展示）
        :type column_statistics: List[str] (optional)
        """
        super().__init__()
        self.logs = logs
        self.logs_op_name = logs_op_name
        self.logs_db_name = logs_db_name
        self.logs_coll_name = logs_coll_name
        self.logs_user_name = logs_user_name
        self.logs_op_detail = logs_op_detail
        self.logs_remote_ip = logs_remote_ip
        self.logs_op_time = logs_op_time
        self.column_statistics = column_statistics

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.logs is not None:
            result['logs'] = self.logs
        if self.logs_op_name is not None:
            result['logs[].opName'] = self.logs_op_name
        if self.logs_db_name is not None:
            result['logs[].dbName'] = self.logs_db_name
        if self.logs_coll_name is not None:
            result['logs[].collName'] = self.logs_coll_name
        if self.logs_user_name is not None:
            result['logs[].userName'] = self.logs_user_name
        if self.logs_op_detail is not None:
            result['logs[].opDetail'] = self.logs_op_detail
        if self.logs_remote_ip is not None:
            result['logs[].remoteIp'] = self.logs_remote_ip
        if self.logs_op_time is not None:
            result['logs[].opTime'] = self.logs_op_time
        if self.column_statistics is not None:
            result['columnStatistics'] = self.column_statistics
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryAuditLogRecordsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('logs') is not None:
            self.logs = m.get('logs')
        if m.get('logs[].opName') is not None:
            self.logs_op_name = m.get('logs[].opName')
        if m.get('logs[].dbName') is not None:
            self.logs_db_name = m.get('logs[].dbName')
        if m.get('logs[].collName') is not None:
            self.logs_coll_name = m.get('logs[].collName')
        if m.get('logs[].userName') is not None:
            self.logs_user_name = m.get('logs[].userName')
        if m.get('logs[].opDetail') is not None:
            self.logs_op_detail = m.get('logs[].opDetail')
        if m.get('logs[].remoteIp') is not None:
            self.logs_remote_ip = m.get('logs[].remoteIp')
        if m.get('logs[].opTime') is not None:
            self.logs_op_time = m.get('logs[].opTime')
        if m.get('columnStatistics') is not None:
            self.column_statistics = m.get('columnStatistics')
        return self
