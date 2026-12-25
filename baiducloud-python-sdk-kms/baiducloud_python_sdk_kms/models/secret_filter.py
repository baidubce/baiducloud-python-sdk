"""
SecretFilter information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SecretFilter(AbstractModel):
    """
    SecretFilter
    """

    def __init__(self, keyword_type=None, keyword=None):
        """
        Initialize SecretFilter instance.

        :param keyword_type: `SecretType`、`SecretId`、`SecretName` 或 `SecretStatus`
        :type keyword_type: str (optional)

        :param keyword: 过滤值列表
        :type keyword: List[str] (optional)
        """
        super().__init__()
        self.keyword_type = keyword_type
        self.keyword = keyword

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
        if self.keyword_type is not None:
            result['keywordType'] = self.keyword_type
        if self.keyword is not None:
            result['keyword'] = self.keyword
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SecretFilter

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keywordType') is not None:
            self.keyword_type = m.get('keywordType')
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')
        return self
