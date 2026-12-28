"""
EvalCode information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalCode(AbstractModel):
    """
    EvalCode
    """

    def __init__(self, language=None, source=None, timeout_seconds=None):
        """
        Initialize EvalCode instance.

        :param language: 脚本语言。支持 PYTHON 和 JAVASCRIPT。
        :type language: str (optional)

        :param source: 代码内容，最多 64 KB。须提供 evaluate(ctx) 入口函数并返回包含 score 的对象。
        :type source: str (optional)

        :param timeout_seconds: 代码执行超时时间，单位为秒，取值为 1 到 60，默认 10。
        :type timeout_seconds: int (optional)
        """
        super().__init__()
        self.language = language
        self.source = source
        self.timeout_seconds = timeout_seconds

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
        if self.language is not None:
            result['language'] = self.language
        if self.source is not None:
            result['source'] = self.source
        if self.timeout_seconds is not None:
            result['timeoutSeconds'] = self.timeout_seconds
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalCode

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('language') is not None:
            self.language = m.get('language')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('timeoutSeconds') is not None:
            self.timeout_seconds = m.get('timeoutSeconds')
        return self
