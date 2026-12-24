"""
TriggerBearerConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cfc.models.trigger_bearer_token import TriggerBearerToken


class TriggerBearerConfig(AbstractModel):
    """
    TriggerBearerConfig
    """

    def __init__(self, tokens=None, path_match_mode=None, path_patterns=None):
        """
        Initialize TriggerBearerConfig instance.

        :param tokens: 允许的 Bearer 令牌列表，支持 1 至 20 项。
        :type tokens: List[TriggerBearerToken] (optional)

        :param path_match_mode: 路径匹配模式，可取 all、whitelist 或 blacklist。
        :type path_match_mode: str (optional)

        :param path_patterns: 路径匹配规则列表。通配符只能用于路径末尾。
        :type path_patterns: List[str] (optional)
        """
        super().__init__()
        self.tokens = tokens
        self.path_match_mode = path_match_mode
        self.path_patterns = path_patterns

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
        if self.tokens is not None:
            result['tokens'] = [i.to_dict() for i in self.tokens]
        if self.path_match_mode is not None:
            result['pathMatchMode'] = self.path_match_mode
        if self.path_patterns is not None:
            result['pathPatterns'] = self.path_patterns
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TriggerBearerConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('tokens') is not None:
            self.tokens = [TriggerBearerToken().from_dict(i) for i in m.get('tokens')]
        if m.get('pathMatchMode') is not None:
            self.path_match_mode = m.get('pathMatchMode')
        if m.get('pathPatterns') is not None:
            self.path_patterns = m.get('pathPatterns')
        return self
