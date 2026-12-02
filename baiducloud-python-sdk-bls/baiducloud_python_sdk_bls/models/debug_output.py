"""
DebugOutput information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DebugOutput(AbstractModel):
    """
    DebugOutput
    """

    def __init__(self, input=None, output=None, dropped=None, error=None):
        """
        Initialize DebugOutput instance.

        :param input: 输入的样例日志原文
        :type input: str (optional)

        :param output: 加工后的日志，JSON 对象字符串。日志被丢弃或执行出错时为空串
        :type output: str (optional)

        :param dropped: 该条日志是否被丢弃，例如命中 `e_drop` 或 `e_output` 时为 true
        :type dropped: bool (optional)

        :param error: error attribute
        :type error: str (optional)
        """
        super().__init__()
        self.input = input
        self.output = output
        self.dropped = dropped
        self.error = error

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
        if self.input is not None:
            result['input'] = self.input
        if self.output is not None:
            result['output'] = self.output
        if self.dropped is not None:
            result['dropped'] = self.dropped
        if self.error is not None:
            result['error'] = self.error
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DebugOutput

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('input') is not None:
            self.input = m.get('input')
        if m.get('output') is not None:
            self.output = m.get('output')
        if m.get('dropped') is not None:
            self.dropped = m.get('dropped')
        if m.get('error') is not None:
            self.error = m.get('error')
        return self
