"""
Taint information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Taint(AbstractModel):
    """
    Taint
    """

    def __init__(self, key=None, value=None, effect=None, time_added=None):
        """
        Initialize Taint instance.

        :param key: Taint Key
        :type key: str (optional)

        :param value: Taint Value
        :type value: str (optional)

        :param effect: effect attribute
        :type effect: str (optional)

        :param time_added: 添加污点的时间点，只有effect为NoExecute时使用
        :type time_added: str (optional)
        """
        super().__init__()
        self.key = key
        self.value = value
        self.effect = effect
        self.time_added = time_added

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
        if self.value is not None:
            result['value'] = self.value
        if self.effect is not None:
            result['effect'] = self.effect
        if self.time_added is not None:
            result['timeAdded'] = self.time_added
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Taint

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')
        if m.get('value') is not None:
            self.value = m.get('value')
        if m.get('effect') is not None:
            self.effect = m.get('effect')
        if m.get('timeAdded') is not None:
            self.time_added = m.get('timeAdded')
        return self
