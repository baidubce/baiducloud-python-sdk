"""
ExperimentAgent information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExperimentAgent(AbstractModel):
    """
    ExperimentAgent
    """

    def __init__(self, id=None, method=None, headers=None, body=None):
        """
        Initialize ExperimentAgent instance.

        :param id: Agent 服务 ID，必填。
        :type id: str (optional)

        :param method: HTTP Method，必填，可选项为[GET, POST]。
        :type method: str (optional)

        :param headers: HTTP 请求头，传入键和值均为字符串的 JSON 对象，可省略。
        :type headers: object (optional)

        :param body: HTTP Body, 选填。
        :type body: str (optional)
        """
        super().__init__()
        self.id = id
        self.method = method
        self.headers = headers
        self.body = body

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
        if self.id is not None:
            result['id'] = self.id
        if self.method is not None:
            result['method'] = self.method
        if self.headers is not None:
            result['headers'] = self.headers
        if self.body is not None:
            result['body'] = self.body
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentAgent

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('method') is not None:
            self.method = m.get('method')
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('body') is not None:
            self.body = m.get('body')
        return self
