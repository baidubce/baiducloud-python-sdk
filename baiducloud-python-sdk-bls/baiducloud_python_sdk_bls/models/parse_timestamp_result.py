"""
ParseTimestampResult information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ParseTimestampResult(AbstractModel):
    """
    ParseTimestampResult
    """

    def __init__(self, src_timestamp=None, parsed_timestamp=None):
        """
        Initialize ParseTimestampResult instance.

        :param src_timestamp: 从样例日志中按 `timestampKey` 和 `dateFormat` 匹配到的原始时间串。未匹配到时为空串
        :type src_timestamp: str (optional)

        :param parsed_timestamp: 解析后的时间。未匹配到时为空串
        :type parsed_timestamp: str (optional)
        """
        super().__init__()
        self.src_timestamp = src_timestamp
        self.parsed_timestamp = parsed_timestamp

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
        if self.src_timestamp is not None:
            result['srcTimestamp'] = self.src_timestamp
        if self.parsed_timestamp is not None:
            result['parsedTimestamp'] = self.parsed_timestamp
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ParseTimestampResult

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('srcTimestamp') is not None:
            self.src_timestamp = m.get('srcTimestamp')
        if m.get('parsedTimestamp') is not None:
            self.parsed_timestamp = m.get('parsedTimestamp')
        return self
