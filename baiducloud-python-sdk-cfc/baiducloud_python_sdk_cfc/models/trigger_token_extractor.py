"""
TriggerTokenExtractor information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TriggerTokenExtractor(AbstractModel):
    """
    TriggerTokenExtractor
    """

    def __init__(self, source=None, name=None, prefix=None):
        """
        Initialize TriggerTokenExtractor instance.

        :param source: 令牌来源，可取 header、query、cookie 或 form。
        :type source: str (optional)

        :param name: 令牌参数名称。
        :type name: str (optional)

        :param prefix: 可选的令牌前缀。
        :type prefix: str (optional)
        """
        super().__init__()
        self.source = source
        self.name = name
        self.prefix = prefix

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
        if self.source is not None:
            result['source'] = self.source
        if self.name is not None:
            result['name'] = self.name
        if self.prefix is not None:
            result['prefix'] = self.prefix
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TriggerTokenExtractor

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')
        return self
