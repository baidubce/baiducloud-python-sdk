"""
FieldRegexRule information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class FieldRegexRule(AbstractModel):
    """
    FieldRegexRule
    """

    def __init__(self, bls_field=None, regex=None):
        """
        Initialize FieldRegexRule instance.

        :param bls_field: 规则作用的字段名。为空的规则会被忽略
        :type bls_field: str (optional)

        :param regex: 匹配该字段值的正则。为空或无法编译时预览失败
        :type regex: str (optional)
        """
        super().__init__()
        self.bls_field = bls_field
        self.regex = regex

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
        if self.bls_field is not None:
            result['field'] = self.bls_field
        if self.regex is not None:
            result['regex'] = self.regex
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: FieldRegexRule

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('field') is not None:
            self.bls_field = m.get('field')
        if m.get('regex') is not None:
            self.regex = m.get('regex')
        return self
