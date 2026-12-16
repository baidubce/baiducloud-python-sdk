"""
Request entity for QueryParameterTemplateDetailsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_mongodb.models.array import Array


class QueryParameterTemplateDetailsResponse(BceResponse):
    """
    QueryParameterTemplateDetailsResponse
    """

    def __init__(
        self,
        parameter_template=None,
        parameter_template_uuid=None,
        parameter_template_name=None,
        parameter_template_cluster_type=None,
        parameter_template_engine_version=None,
        parameter_template_description=None,
        parameter_template_type=None,
        parameter_template_parameters=None,
        parameter_template_need_restart=None,
        parameter_template_create_time=None,
        parameter_template_last_modify=None,
    ):
        """
        Initialize QueryParameterTemplateDetailsResponse response.

        :param parameter_template: 参数模板详情。
        :type parameter_template: object (optional)

        :param parameter_template_uuid: 参数模板 ID。
        :type parameter_template_uuid: str (optional)

        :param parameter_template_name: 参数模板名称。
        :type parameter_template_name: str (optional)

        :param parameter_template_cluster_type: 实例类型。
        :type parameter_template_cluster_type: str (optional)

        :param parameter_template_engine_version: 数据库引擎版本。
        :type parameter_template_engine_version: str (optional)

        :param parameter_template_description: 参数模板描述。
        :type parameter_template_description: str (optional)

        :param parameter_template_type: 参数模板类型。
        :type parameter_template_type: str (optional)

        :param parameter_template_parameters: parameter_template_parameters field
        :type parameter_template_parameters: Array (optional)

        :param parameter_template_need_restart: 应用参数模板后是否需要重启实例。
        :type parameter_template_need_restart: bool (optional)

        :param parameter_template_create_time: 创建时间。
        :type parameter_template_create_time: str (optional)

        :param parameter_template_last_modify: 最近修改时间。
        :type parameter_template_last_modify: str (optional)
        """
        super().__init__()
        self.parameter_template = parameter_template
        self.parameter_template_uuid = parameter_template_uuid
        self.parameter_template_name = parameter_template_name
        self.parameter_template_cluster_type = parameter_template_cluster_type
        self.parameter_template_engine_version = parameter_template_engine_version
        self.parameter_template_description = parameter_template_description
        self.parameter_template_type = parameter_template_type
        self.parameter_template_parameters = parameter_template_parameters
        self.parameter_template_need_restart = parameter_template_need_restart
        self.parameter_template_create_time = parameter_template_create_time
        self.parameter_template_last_modify = parameter_template_last_modify

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.parameter_template is not None:
            result['parameterTemplate'] = self.parameter_template
        if self.parameter_template_uuid is not None:
            result['parameterTemplate.uuid'] = self.parameter_template_uuid
        if self.parameter_template_name is not None:
            result['parameterTemplate.name'] = self.parameter_template_name
        if self.parameter_template_cluster_type is not None:
            result['parameterTemplate.clusterType'] = self.parameter_template_cluster_type
        if self.parameter_template_engine_version is not None:
            result['parameterTemplate.engineVersion'] = self.parameter_template_engine_version
        if self.parameter_template_description is not None:
            result['parameterTemplate.description'] = self.parameter_template_description
        if self.parameter_template_type is not None:
            result['parameterTemplate.type'] = self.parameter_template_type
        if self.parameter_template_parameters is not None:
            result['parameterTemplate.parameters'] = self.parameter_template_parameters.to_dict()
        if self.parameter_template_need_restart is not None:
            result['parameterTemplate.needRestart'] = self.parameter_template_need_restart
        if self.parameter_template_create_time is not None:
            result['parameterTemplate.createTime'] = self.parameter_template_create_time
        if self.parameter_template_last_modify is not None:
            result['parameterTemplate.lastModify'] = self.parameter_template_last_modify
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryParameterTemplateDetailsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('parameterTemplate') is not None:
            self.parameter_template = m.get('parameterTemplate')
        if m.get('parameterTemplate.uuid') is not None:
            self.parameter_template_uuid = m.get('parameterTemplate.uuid')
        if m.get('parameterTemplate.name') is not None:
            self.parameter_template_name = m.get('parameterTemplate.name')
        if m.get('parameterTemplate.clusterType') is not None:
            self.parameter_template_cluster_type = m.get('parameterTemplate.clusterType')
        if m.get('parameterTemplate.engineVersion') is not None:
            self.parameter_template_engine_version = m.get('parameterTemplate.engineVersion')
        if m.get('parameterTemplate.description') is not None:
            self.parameter_template_description = m.get('parameterTemplate.description')
        if m.get('parameterTemplate.type') is not None:
            self.parameter_template_type = m.get('parameterTemplate.type')
        if m.get('parameterTemplate.parameters') is not None:
            self.parameter_template_parameters = Array().from_dict(m.get('parameterTemplate.parameters'))
        if m.get('parameterTemplate.needRestart') is not None:
            self.parameter_template_need_restart = m.get('parameterTemplate.needRestart')
        if m.get('parameterTemplate.createTime') is not None:
            self.parameter_template_create_time = m.get('parameterTemplate.createTime')
        if m.get('parameterTemplate.lastModify') is not None:
            self.parameter_template_last_modify = m.get('parameterTemplate.lastModify')
        return self
