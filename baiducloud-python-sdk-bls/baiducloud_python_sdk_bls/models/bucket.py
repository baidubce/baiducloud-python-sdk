"""
Bucket information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Bucket(AbstractModel):
    """
    Bucket
    """

    def __init__(self, key=None, doc_count=None, start=None, end=None, count=None):
        """
        Initialize Bucket instance.

        :param key: 桶的对齐起点（毫秒时间戳）
        :type key: int (optional)

        :param doc_count: 时间区间内的文档数量
        :type doc_count: int (optional)

        :param start: 桶实际开始时间（毫秒时间戳）。首桶夹到查询开始时间
        :type start: int (optional)

        :param end: 桶实际结束时间（毫秒时间戳）。末桶夹到查询结束时间
        :type end: int (optional)

        :param count: 桶内日志条数。没有日志的时间段也会返回 `count=0` 的桶，保证时间轴连续
        :type count: int (optional)
        """
        super().__init__()
        self.key = key
        self.doc_count = doc_count
        self.start = start
        self.end = end
        self.count = count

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
        if self.key is not None:
            result['key'] = self.key
        if self.doc_count is not None:
            result['doc_count'] = self.doc_count
        if self.start is not None:
            result['start'] = self.start
        if self.end is not None:
            result['end'] = self.end
        if self.count is not None:
            result['count'] = self.count
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Bucket

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')
        if m.get('doc_count') is not None:
            self.doc_count = m.get('doc_count')
        if m.get('start') is not None:
            self.start = m.get('start')
        if m.get('end') is not None:
            self.end = m.get('end')
        if m.get('count') is not None:
            self.count = m.get('count')
        return self
