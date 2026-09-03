"""
Request entity for CreateWorkflowCreateFlowRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateWorkflowCreateFlowRequest(AbstractModel):
    """
    Request entity for CreateWorkflowCreateFlowRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, type, definition, description=None):
        """
        Initialize CreateWorkflowCreateFlowRequest request entity.

        :param name: 工作流的名字，最大长度: 128，最小长度: 1
        :type name: str (required)

        :param type: 类型，当前为固定值 \"FDL\"
        :type type: str (required)

        :param definition: 自定义的 yaml，最大长度10000
        :type definition: str (required)

        :param description: 一个简短的说明 0-128字符
        :type description: str (optional)
        """
        super().__init__()
        self.name = name
        self.type = type
        self.definition = definition
        self.description = description

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.type is not None:
            result['type'] = self.type
        if self.definition is not None:
            result['definition'] = self.definition
        if self.description is not None:
            result['description'] = self.description
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateWorkflowCreateFlowRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('definition') is not None:
            self.definition = m.get('definition')
        if m.get('description') is not None:
            self.description = m.get('description')
        return self
