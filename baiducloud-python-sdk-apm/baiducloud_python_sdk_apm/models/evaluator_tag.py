"""
EvaluatorTag information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvaluatorTag(AbstractModel):
    """
    EvaluatorTag
    """

    def __init__(self, name=None, evaluator_count=None):
        """
        Initialize EvaluatorTag instance.

        :param name: 标签名称。
        :type name: str (optional)

        :param evaluator_count: 标签下评估器数量。
        :type evaluator_count: int (optional)
        """
        super().__init__()
        self.name = name
        self.evaluator_count = evaluator_count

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
        if self.name is not None:
            result['name'] = self.name
        if self.evaluator_count is not None:
            result['evaluatorCount'] = self.evaluator_count
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvaluatorTag

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('evaluatorCount') is not None:
            self.evaluator_count = m.get('evaluatorCount')
        return self
