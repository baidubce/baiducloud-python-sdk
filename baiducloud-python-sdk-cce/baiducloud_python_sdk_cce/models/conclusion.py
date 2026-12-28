"""
Conclusion information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Conclusion(AbstractModel):
    """
    Conclusion
    """

    def __init__(self, result=None, problem=None, cause=None, suggestion=None):
        """
        Initialize Conclusion instance.

        :param result: 诊断结论，可选 [ normal（正常）, abnormal（异常）, failed（失败） ]
        :type result: str (optional)

        :param problem: 问题描述
        :type problem: str (optional)

        :param cause: 原因分析
        :type cause: str (optional)

        :param suggestion: 修复建议
        :type suggestion: str (optional)
        """
        super().__init__()
        self.result = result
        self.problem = problem
        self.cause = cause
        self.suggestion = suggestion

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
        if self.result is not None:
            result['result'] = self.result
        if self.problem is not None:
            result['problem'] = self.problem
        if self.cause is not None:
            result['cause'] = self.cause
        if self.suggestion is not None:
            result['suggestion'] = self.suggestion
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Conclusion

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('problem') is not None:
            self.problem = m.get('problem')
        if m.get('cause') is not None:
            self.cause = m.get('cause')
        if m.get('suggestion') is not None:
            self.suggestion = m.get('suggestion')
        return self
