"""
DeployConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.canary_strategy_conf import CanaryStrategyConf

from baiducloud_python_sdk_aihc.models.schedule_conf import ScheduleConf


class DeployConf(AbstractModel):
    """
    DeployConf
    """

    def __init__(self, canary_strategy=None, schedule=None):
        """
        Initialize DeployConf instance.

        :param canary_strategy: canary_strategy attribute
        :type canary_strategy: CanaryStrategyConf (optional)

        :param schedule: schedule attribute
        :type schedule: ScheduleConf (optional)
        """
        super().__init__()
        self.canary_strategy = canary_strategy
        self.schedule = schedule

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
        if self.canary_strategy is not None:
            result['canaryStrategy'] = self.canary_strategy.to_dict()
        if self.schedule is not None:
            result['schedule'] = self.schedule.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeployConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('canaryStrategy') is not None:
            self.canary_strategy = CanaryStrategyConf().from_dict(m.get('canaryStrategy'))
        if m.get('schedule') is not None:
            self.schedule = ScheduleConf().from_dict(m.get('schedule'))
        return self
