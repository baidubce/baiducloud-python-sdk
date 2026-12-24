"""
TimeBasedScaleInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TimeBasedScaleInfo(AbstractModel):
    """
    TimeBasedScaleInfo
    """

    def __init__(
        self,
        desired_replicas=None,
        type=None,
        hour=None,
        minute=None,
        second=None,
        day_of_week=None,
        day_of_month=None,
        cron=None,
    ):
        """
        Initialize TimeBasedScaleInfo instance.

        :param desired_replicas: 必填。到达设定时间后的目标实例数
        :type desired_replicas: int (optional)

        :param type: 必填。周期类型：day（每天）、week（每周）、month（每月）、cron（cron表达式）
        :type type: str (optional)

        :param hour: type不为cron时填写。时，0～23
        :type hour: int (optional)

        :param minute: type不为cron时填写。分，0～59
        :type minute: int (optional)

        :param second: type不为cron时填写。秒，0～59
        :type second: int (optional)

        :param day_of_week: type为week时填写。星期，0～6
        :type day_of_week: int (optional)

        :param day_of_month: type为month时填写。日期，1～31
        :type day_of_month: int (optional)

        :param cron: type为cron时必填。6段cron表达式：秒 分 时 日 月 周
        :type cron: str (optional)
        """
        super().__init__()
        self.desired_replicas = desired_replicas
        self.type = type
        self.hour = hour
        self.minute = minute
        self.second = second
        self.day_of_week = day_of_week
        self.day_of_month = day_of_month
        self.cron = cron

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
        if self.desired_replicas is not None:
            result['desiredReplicas'] = self.desired_replicas
        if self.type is not None:
            result['type'] = self.type
        if self.hour is not None:
            result['hour'] = self.hour
        if self.minute is not None:
            result['minute'] = self.minute
        if self.second is not None:
            result['second'] = self.second
        if self.day_of_week is not None:
            result['dayOfWeek'] = self.day_of_week
        if self.day_of_month is not None:
            result['dayOfMonth'] = self.day_of_month
        if self.cron is not None:
            result['cron'] = self.cron
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TimeBasedScaleInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('desiredReplicas') is not None:
            self.desired_replicas = m.get('desiredReplicas')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('hour') is not None:
            self.hour = m.get('hour')
        if m.get('minute') is not None:
            self.minute = m.get('minute')
        if m.get('second') is not None:
            self.second = m.get('second')
        if m.get('dayOfWeek') is not None:
            self.day_of_week = m.get('dayOfWeek')
        if m.get('dayOfMonth') is not None:
            self.day_of_month = m.get('dayOfMonth')
        if m.get('cron') is not None:
            self.cron = m.get('cron')
        return self
