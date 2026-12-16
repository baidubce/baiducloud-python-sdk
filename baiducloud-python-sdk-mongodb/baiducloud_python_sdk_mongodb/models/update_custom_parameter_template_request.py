"""
Request entity for UpdateCustomParameterTemplateRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_mongodb.models.array import Array


class UpdateCustomParameterTemplateRequest(AbstractModel):
    """
    Request entity for UpdateCustomParameterTemplateRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        template_id,
        name,
        parameters_name,
        parameters_value,
        cluster_type=None,
        engine_version=None,
        description=None,
        parameters=None,
    ):
        """
        Initialize UpdateCustomParameterTemplateRequest request entity.

        :param template_id: template_id parameter
        :type template_id: str (required)

        :param name: 参数模板名称。
        :type name: str (required)

        :param cluster_type: 实例类型。创建后不可修改。
        :type cluster_type: str (optional)

        :param engine_version: 数据库引擎版本。创建后不可修改。
        :type engine_version: str (optional)

        :param description: 参数模板描述。UTF-8 编码长度不超过 256 字节。
        :type description: str (optional)

        :param parameters: parameters parameter
        :type parameters: Array (optional)

        :param parameters_name: 参数名称。
        :type parameters_name: str (required)

        :param parameters_value: 参数值。
        :type parameters_value: str (required)
        """
        super().__init__()
        self.template_id = template_id
        self.name = name
        self.cluster_type = cluster_type
        self.engine_version = engine_version
        self.description = description
        self.parameters = parameters
        self.parameters_name = parameters_name
        self.parameters_value = parameters_value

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
        if self.cluster_type is not None:
            result['clusterType'] = self.cluster_type
        if self.engine_version is not None:
            result['engineVersion'] = self.engine_version
        if self.description is not None:
            result['description'] = self.description
        if self.parameters is not None:
            result['parameters'] = self.parameters.to_dict()
        if self.parameters_name is not None:
            result['parameters[].name'] = self.parameters_name
        if self.parameters_value is not None:
            result['parameters[].value'] = self.parameters_value
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateCustomParameterTemplateRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('templateId') is not None:
            self.template_id = m.get('templateId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('clusterType') is not None:
            self.cluster_type = m.get('clusterType')
        if m.get('engineVersion') is not None:
            self.engine_version = m.get('engineVersion')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('parameters') is not None:
            self.parameters = Array().from_dict(m.get('parameters'))
        if m.get('parameters[].name') is not None:
            self.parameters_name = m.get('parameters[].name')
        if m.get('parameters[].value') is not None:
            self.parameters_value = m.get('parameters[].value')
        return self
