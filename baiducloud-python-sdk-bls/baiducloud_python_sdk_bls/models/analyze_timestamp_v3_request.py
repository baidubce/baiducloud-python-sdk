"""
Request entity for AnalyzeTimestampV3Request information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AnalyzeTimestampV3Request(AbstractModel):
    """
    Request entity for AnalyzeTimestampV3Request operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, timestamp_key, date_format, sample_log):
        """
        Initialize AnalyzeTimestampV3Request request entity.

        :param timestamp_key: 样例日志中存放时间的字段名
        :type timestamp_key: str (required)

        :param date_format: 时间格式，必须是服务端支持的格式，否则返回 400
        :type date_format: str (required)

        :param sample_log: 样例日志
        :type sample_log: str (required)
        """
        super().__init__()
        self.timestamp_key = timestamp_key
        self.date_format = date_format
        self.sample_log = sample_log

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
        if self.timestamp_key is not None:
            result['timestampKey'] = self.timestamp_key
        if self.date_format is not None:
            result['dateFormat'] = self.date_format
        if self.sample_log is not None:
            result['sampleLog'] = self.sample_log
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AnalyzeTimestampV3Request

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('timestampKey') is not None:
            self.timestamp_key = m.get('timestampKey')
        if m.get('dateFormat') is not None:
            self.date_format = m.get('dateFormat')
        if m.get('sampleLog') is not None:
            self.sample_log = m.get('sampleLog')
        return self
