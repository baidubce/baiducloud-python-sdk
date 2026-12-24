"""
TimeBasedScaleConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.time_based_scale_info import TimeBasedScaleInfo


class TimeBasedScaleConf(AbstractModel):
    """
    TimeBasedScaleConf
    """

    def __init__(self, enable=None, items=None):
        """
        Initialize TimeBasedScaleConf instance.

        :param enable: 选填。是否开启定时扩缩容，默认false
        :type enable: bool (optional)

        :param items: 开启时必填。定时规则列表
        :type items: List[TimeBasedScaleInfo] (optional)
        """
        super().__init__()
        self.enable = enable
        self.items = items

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
        if self.items is not None:
            result['items'] = [i.to_dict() for i in self.items]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TimeBasedScaleConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')
        if m.get('items') is not None:
            self.items = [TimeBasedScaleInfo().from_dict(i) for i in m.get('items')]
        return self
