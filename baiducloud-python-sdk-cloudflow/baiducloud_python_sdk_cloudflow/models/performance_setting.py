"""
PerformanceSetting information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PerformanceSetting(AbstractModel):
    """
    PerformanceSetting
    """

    def __init__(self, start_time=None, end_time=None, qps=None, band_width_in_mb=None):
        """
        Initialize PerformanceSetting instance.

        :param start_time: 时段开始时间，格式 HH:MM
        :type start_time: str (optional)

        :param end_time: 时段结束时间，格式 HH:MM
        :type end_time: str (optional)

        :param qps: 该时段QPS限制
        :type qps: int (optional)

        :param band_width_in_mb: 该时段带宽限制（MB/s）
        :type band_width_in_mb: int (optional)
        """
        super().__init__()
        self.start_time = start_time
        self.end_time = end_time
        self.qps = qps
        self.band_width_in_mb = band_width_in_mb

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
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.qps is not None:
            result['qps'] = self.qps
        if self.band_width_in_mb is not None:
            result['bandWidthInMb'] = self.band_width_in_mb
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PerformanceSetting

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('qps') is not None:
            self.qps = m.get('qps')
        if m.get('bandWidthInMb') is not None:
            self.band_width_in_mb = m.get('bandWidthInMb')
        return self
