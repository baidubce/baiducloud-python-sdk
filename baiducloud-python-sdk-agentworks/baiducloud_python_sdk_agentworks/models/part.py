"""
Part information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Part(AbstractModel):
    """
    Part
    """

    def __init__(self, type=None, text=None):
        """
        Initialize Part instance.

        :param type: 片段类型：step-start、reasoning、text、step-finish。
        :type type: str (optional)

        :param text: 片段内容。step-start 与 step-finish 为空串。
        :type text: str (optional)
        """
        super().__init__()
        self.type = type
        self.text = text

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
        if self.type is not None:
            result['type'] = self.type
        if self.text is not None:
            result['text'] = self.text
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Part

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('text') is not None:
            self.text = m.get('text')
        return self
