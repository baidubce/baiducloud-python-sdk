"""
InsPendingAlertConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InsPendingAlertConf(AbstractModel):
    """
    InsPendingAlertConf
    """

    def __init__(self, enable=None, duration_min=None):
        """
        Initialize InsPendingAlertConf instance.

        :param enable: 选填。是否开启Pending告警，默认false
        :type enable: bool (optional)

        :param duration_min: 选填。Pending持续时间阈值，单位分钟
        :type duration_min: int (optional)
        """
        super().__init__()
        self.enable = enable
        self.duration_min = duration_min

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
        if self.enable is not None:
            result['enable'] = self.enable
        if self.duration_min is not None:
            result['durationMin'] = self.duration_min
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InsPendingAlertConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')
        if m.get('durationMin') is not None:
            self.duration_min = m.get('durationMin')
        return self
