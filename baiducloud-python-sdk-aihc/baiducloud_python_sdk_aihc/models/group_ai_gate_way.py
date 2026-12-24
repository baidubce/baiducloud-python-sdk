"""
GroupAIGateWay information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.group_token import GroupToken


class GroupAIGateWay(AbstractModel):
    """
    GroupAIGateWay
    """

    def __init__(self, base_path=None, tokens=None):
        """
        Initialize GroupAIGateWay instance.

        :param base_path: 访问地址的基路径，格式为/g-xxxxxxxxxxxx/
        :type base_path: str (optional)

        :param tokens: tokens attribute
        :type tokens: GroupToken (optional)
        """
        super().__init__()
        self.base_path = base_path
        self.tokens = tokens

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
        if self.base_path is not None:
            result['basePath'] = self.base_path
        if self.tokens is not None:
            result['tokens'] = self.tokens.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GroupAIGateWay

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('basePath') is not None:
            self.base_path = m.get('basePath')
        if m.get('tokens') is not None:
            self.tokens = GroupToken().from_dict(m.get('tokens'))
        return self
