"""
HTTPGetAction information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class HTTPGetAction(AbstractModel):
    """
    HTTPGetAction
    """

    def __init__(self, path=None, port=None):
        """
        Initialize HTTPGetAction instance.

        :param path: 必填。探针的调用路径
        :type path: str (optional)

        :param port: 必填。探针的调用端口号
        :type port: int (optional)
        """
        super().__init__()
        self.path = path
        self.port = port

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
        if self.path is not None:
            result['path'] = self.path
        if self.port is not None:
            result['port'] = self.port
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: HTTPGetAction

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('path') is not None:
            self.path = m.get('path')
        if m.get('port') is not None:
            self.port = m.get('port')
        return self
