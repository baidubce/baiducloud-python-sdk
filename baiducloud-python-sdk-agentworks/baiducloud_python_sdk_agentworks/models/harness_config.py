"""
HarnessConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_agentworks.models.tools_config import ToolsConfig


class HarnessConfig(AbstractModel):
    """
    HarnessConfig
    """

    def __init__(self, tools=None):
        """
        Initialize HarnessConfig instance.

        :param tools: tools attribute
        :type tools: ToolsConfig (optional)
        """
        super().__init__()
        self.tools = tools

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
        if self.tools is not None:
            result['tools'] = self.tools.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: HarnessConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('tools') is not None:
            self.tools = ToolsConfig().from_dict(m.get('tools'))
        return self
