"""
TriggerJwtConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cfc.models.trigger_jwks import TriggerJwks

from baiducloud_python_sdk_cfc.models.trigger_token_extractor import TriggerTokenExtractor

from baiducloud_python_sdk_cfc.models.trigger_claim_mapping import TriggerClaimMapping


class TriggerJwtConfig(AbstractModel):
    """
    TriggerJwtConfig
    """

    def __init__(self, jwks=None, token_extractors=None, claim_mapping=None, path_match_mode=None, path_patterns=None):
        """
        Initialize TriggerJwtConfig instance.

        :param jwks: jwks attribute
        :type jwks: TriggerJwks (optional)

        :param token_extractors: 读取令牌的位置列表。
        :type token_extractors: List[TriggerTokenExtractor] (optional)

        :param claim_mapping: 需要转发的声明及其目标位置。
        :type claim_mapping: List[TriggerClaimMapping] (optional)

        :param path_match_mode: 路径匹配模式，可取 all、whitelist 或 blacklist。
        :type path_match_mode: str (optional)

        :param path_patterns: 路径匹配规则列表。通配符只能用于路径末尾。
        :type path_patterns: List[str] (optional)
        """
        super().__init__()
        self.jwks = jwks
        self.token_extractors = token_extractors
        self.claim_mapping = claim_mapping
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
        if self.jwks is not None:
            result['jwks'] = self.jwks.to_dict()
        if self.token_extractors is not None:
            result['tokenExtractors'] = [i.to_dict() for i in self.token_extractors]
        if self.claim_mapping is not None:
            result['claimMapping'] = [i.to_dict() for i in self.claim_mapping]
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
        :rtype: TriggerJwtConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('jwks') is not None:
            self.jwks = TriggerJwks().from_dict(m.get('jwks'))
        if m.get('tokenExtractors') is not None:
            self.token_extractors = [TriggerTokenExtractor().from_dict(i) for i in m.get('tokenExtractors')]
        if m.get('claimMapping') is not None:
            self.claim_mapping = [TriggerClaimMapping().from_dict(i) for i in m.get('claimMapping')]
        if m.get('pathMatchMode') is not None:
            self.path_match_mode = m.get('pathMatchMode')
        if m.get('pathPatterns') is not None:
            self.path_patterns = m.get('pathPatterns')
        return self
