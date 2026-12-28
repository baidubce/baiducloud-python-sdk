"""
EvalRunMode information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalRunMode(AbstractModel):
    """
    EvalRunMode
    """

    def __init__(
        self,
        mode=None,
        begin_timestamp=None,
        end_timestamp=None,
        sample_rate=None,
        total_sample_count=None,
        sample_count=None,
        sample_period_seconds=None,
    ):
        """
        Initialize EvalRunMode instance.

        :param mode: 运行模式，可选项为 CONTINUOUS - 持续评估 BACKFILL - 评估历史数据。
        :type mode: str (optional)

        :param begin_timestamp: 运行开始时间，UTC时间。
        :type begin_timestamp: str (optional)

        :param end_timestamp: 运行结束时间，UTC时间，未结束时不返回。
        :type end_timestamp: str (optional)

        :param sample_rate: 采样率，取值(0, 1]。
        :type sample_rate: float (optional)

        :param total_sample_count: 总采样条数，0表示不限制。
        :type total_sample_count: int (optional)

        :param sample_count: 单周期最大采样条数，0表示不限制，仅CONTINUOUS返回。
        :type sample_count: int (optional)

        :param sample_period_seconds: 采样周期，单位为秒，仅CONTINUOUS返回。
        :type sample_period_seconds: int (optional)
        """
        super().__init__()
        self.mode = mode
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp
        self.sample_rate = sample_rate
        self.total_sample_count = total_sample_count
        self.sample_count = sample_count
        self.sample_period_seconds = sample_period_seconds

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
        if self.mode is not None:
            result['mode'] = self.mode
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.sample_rate is not None:
            result['sampleRate'] = self.sample_rate
        if self.total_sample_count is not None:
            result['totalSampleCount'] = self.total_sample_count
        if self.sample_count is not None:
            result['sampleCount'] = self.sample_count
        if self.sample_period_seconds is not None:
            result['samplePeriodSeconds'] = self.sample_period_seconds
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalRunMode

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('sampleRate') is not None:
            self.sample_rate = m.get('sampleRate')
        if m.get('totalSampleCount') is not None:
            self.total_sample_count = m.get('totalSampleCount')
        if m.get('sampleCount') is not None:
            self.sample_count = m.get('sampleCount')
        if m.get('samplePeriodSeconds') is not None:
            self.sample_period_seconds = m.get('samplePeriodSeconds')
        return self
