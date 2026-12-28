"""
EvalScoreDistributionItem information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalScoreDistributionItem(AbstractModel):
    """
    EvalScoreDistributionItem
    """

    def __init__(self, value=None, count=None, lower_bound=None, upper_bound=None, others=None):
        """
        Initialize EvalScoreDistributionItem instance.

        :param value: 对应的取值。
        :type value: str (optional)

        :param count: 落入该桶的评估次数。
        :type count: int (optional)

        :param lower_bound: 桶下界（含）。
        :type lower_bound: float (optional)

        :param upper_bound: 桶上界（最后一个桶为含，其余为不含）。
        :type upper_bound: float (optional)

        :param others: 是否汇总其他取值。
        :type others: bool (optional)
        """
        super().__init__()
        self.value = value
        self.count = count
        self.lower_bound = lower_bound
        self.upper_bound = upper_bound
        self.others = others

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
        if self.value is not None:
            result['value'] = self.value
        if self.count is not None:
            result['count'] = self.count
        if self.lower_bound is not None:
            result['lowerBound'] = self.lower_bound
        if self.upper_bound is not None:
            result['upperBound'] = self.upper_bound
        if self.others is not None:
            result['others'] = self.others
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalScoreDistributionItem

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('value') is not None:
            self.value = m.get('value')
        if m.get('count') is not None:
            self.count = m.get('count')
        if m.get('lowerBound') is not None:
            self.lower_bound = m.get('lowerBound')
        if m.get('upperBound') is not None:
            self.upper_bound = m.get('upperBound')
        if m.get('others') is not None:
            self.others = m.get('others')
        return self
