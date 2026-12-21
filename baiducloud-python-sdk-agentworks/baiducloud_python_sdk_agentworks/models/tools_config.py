"""
ToolsConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ToolsConfig(AbstractModel):
    """
    ToolsConfig
    """

    def __init__(self, builtin=None, deny=None, bash=None):
        """
        Initialize ToolsConfig instance.

        :param builtin: 放行的抽象工具名，取值见下方「抽象工具」。未识别取值返回 400 InvalidArgument。
        :type builtin: List[str] (optional)

        :param deny: deny attribute
        :type deny: List[str] (optional)

        :param bash: bash attribute
        :type bash: Dict[str, str] (optional)
        """
        super().__init__()
        self.builtin = builtin
        self.deny = deny
        self.bash = bash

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
        if self.builtin is not None:
            result['builtin'] = self.builtin
        if self.deny is not None:
            result['deny'] = self.deny
        if self.bash is not None:
            result['bash'] = self.bash
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ToolsConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('builtin') is not None:
            self.builtin = m.get('builtin')
        if m.get('deny') is not None:
            self.deny = m.get('deny')
        if m.get('bash') is not None:
            self.bash = m.get('bash')
        return self
