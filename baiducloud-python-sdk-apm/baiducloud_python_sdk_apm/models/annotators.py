"""
Annotators information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Annotators(AbstractModel):
    """
    Annotators
    """

    def __init__(self, annotator=None, annotator_name=None):
        """
        Initialize Annotators instance.

        :param annotator: 标注人的 IAM 用户 ID，可用于筛选队列项。
        :type annotator: str (optional)

        :param annotator_name: 标注人用户名，未获取到时省略。
        :type annotator_name: str (optional)
        """
        super().__init__()
        self.annotator = annotator
        self.annotator_name = annotator_name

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
        if self.annotator is not None:
            result['annotator'] = self.annotator
        if self.annotator_name is not None:
            result['annotatorName'] = self.annotator_name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Annotators

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('annotator') is not None:
            self.annotator = m.get('annotator')
        if m.get('annotatorName') is not None:
            self.annotator_name = m.get('annotatorName')
        return self
