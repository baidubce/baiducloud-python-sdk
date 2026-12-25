"""
DailySchedule information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DailySchedule(AbstractModel):
    """
    DailySchedule
    """

    def __init__(self, start=None, end=None):
        """
        Initialize DailySchedule instance.

        :param start: 每日开始时间，格式 HH:MM
        :type start: str (optional)

        :param end: 每日结束时间，格式 HH:MM
        :type end: str (optional)
        """
        super().__init__()
        self.start = start
        self.end = end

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
        if self.start is not None:
            result['start'] = self.start
        if self.end is not None:
            result['end'] = self.end
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DailySchedule

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('start') is not None:
            self.start = m.get('start')
        if m.get('end') is not None:
            self.end = m.get('end')
        return self
