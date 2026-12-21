"""
ToolDef information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ToolDef(AbstractModel):
    """
    ToolDef
    """

    def __init__(self, name=None, description=None, input_schema=None):
        """
        Initialize ToolDef instance.

        :param name: 工具名称。
        :type name: str (optional)

        :param description: 工具描述。
        :type description: str (optional)

        :param input_schema: 工具入参的 JSON Schema，结构由 MCP 服务自己定义，平台原样透传。
        :type input_schema: Dict[str, object] (optional)
        """
        super().__init__()
        self.name = name
        self.description = description
        self.input_schema = input_schema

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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.input_schema is not None:
            result['inputSchema'] = self.input_schema
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ToolDef

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('inputSchema') is not None:
            self.input_schema = m.get('inputSchema')
        return self
