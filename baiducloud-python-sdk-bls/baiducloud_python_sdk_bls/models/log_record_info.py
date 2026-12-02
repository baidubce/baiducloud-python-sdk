"""
LogRecordInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.tag import Tag


class LogRecordInfo(AbstractModel):
    """
    LogRecordInfo
    """

    def __init__(self, row_id=None, timestamp=None, stream=None, tags=None, offset=None, message=None):
        """
        Initialize LogRecordInfo instance.

        :param row_id: row_id attribute
        :type row_id: str (optional)

        :param timestamp: 日志时间（毫秒时间戳）
        :type timestamp: int (optional)

        :param stream: 日志流名称
        :type stream: str (optional)

        :param tags: 标签列表
        :type tags: List[Tag] (optional)

        :param offset: 日志在分片内的偏移量
        :type offset: int (optional)

        :param message: 日志原文
        :type message: str (optional)
        """
        super().__init__()
        self.row_id = row_id
        self.timestamp = timestamp
        self.stream = stream
        self.tags = tags
        self.offset = offset
        self.message = message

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
        if self.row_id is not None:
            result['@rowId'] = self.row_id
        if self.timestamp is not None:
            result['timestamp'] = self.timestamp
        if self.stream is not None:
            result['stream'] = self.stream
        if self.tags is not None:
            result['tags'] = [i.to_dict() for i in self.tags]
        if self.offset is not None:
            result['offset'] = self.offset
        if self.message is not None:
            result['message'] = self.message
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: LogRecordInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('@rowId') is not None:
            self.row_id = m.get('@rowId')
        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')
        if m.get('stream') is not None:
            self.stream = m.get('stream')
        if m.get('tags') is not None:
            self.tags = [Tag().from_dict(i) for i in m.get('tags')]
        if m.get('offset') is not None:
            self.offset = m.get('offset')
        if m.get('message') is not None:
            self.message = m.get('message')
        return self
