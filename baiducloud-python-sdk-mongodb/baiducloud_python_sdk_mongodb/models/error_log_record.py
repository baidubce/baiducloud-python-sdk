"""
ErrorLogRecord information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ErrorLogRecord(AbstractModel):
    """
    ErrorLogRecord
    """

    def __init__(self, operation_time=None, category=None, content=None, conn_info=None):
        """
        Initialize ErrorLogRecord instance.

        :param operation_time: 日志发生时间，ISO 8601 格式。
        :type operation_time: str (optional)

        :param category: 错误日志分类（如 NETWORK、STORAGE 等）。
        :type category: str (optional)

        :param content: 错误日志内容。
        :type content: str (optional)

        :param conn_info: 连接信息（如客户端 IP:Port）。
        :type conn_info: str (optional)
        """
        super().__init__()
        self.operation_time = operation_time
        self.category = category
        self.content = content
        self.conn_info = conn_info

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
        if self.operation_time is not None:
            result['operationTime'] = self.operation_time
        if self.category is not None:
            result['category'] = self.category
        if self.content is not None:
            result['content'] = self.content
        if self.conn_info is not None:
            result['connInfo'] = self.conn_info
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ErrorLogRecord

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('operationTime') is not None:
            self.operation_time = m.get('operationTime')
        if m.get('category') is not None:
            self.category = m.get('category')
        if m.get('content') is not None:
            self.content = m.get('content')
        if m.get('connInfo') is not None:
            self.conn_info = m.get('connInfo')
        return self
