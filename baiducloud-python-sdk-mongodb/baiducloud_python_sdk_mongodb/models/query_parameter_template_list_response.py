"""
Request entity for QueryParameterTemplateListResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class QueryParameterTemplateListResponse(BceResponse):
    """
    QueryParameterTemplateListResponse
    """

    def __init__(
        self,
        templates=None,
        templates_uuid=None,
        templates_name=None,
        templates_cluster_type=None,
        templates_engine_version=None,
        templates_description=None,
        templates_type=None,
        templates_parameter_count=None,
        templates_need_restart=None,
        templates_create_time=None,
        templates_last_modify=None,
    ):
        """
        Initialize QueryParameterTemplateListResponse response.

        :param templates: 参数模板列表。
        :type templates: List[object] (optional)

        :param templates_uuid: 参数模板 ID。
        :type templates_uuid: str (optional)

        :param templates_name: 参数模板名称。
        :type templates_name: str (optional)

        :param templates_cluster_type: 实例类型。
        :type templates_cluster_type: str (optional)

        :param templates_engine_version: 数据库引擎版本。
        :type templates_engine_version: str (optional)

        :param templates_description: 参数模板描述。
        :type templates_description: str (optional)

        :param templates_type: 参数模板类型。`system`：系统默认模板；`custom`：自定义模板。
        :type templates_type: str (optional)

        :param templates_parameter_count: 参数数量。
        :type templates_parameter_count: int (optional)

        :param templates_need_restart: 应用参数模板后是否需要重启实例。
        :type templates_need_restart: bool (optional)

        :param templates_create_time: 创建时间。
        :type templates_create_time: str (optional)

        :param templates_last_modify: 最近修改时间。
        :type templates_last_modify: str (optional)
        """
        super().__init__()
        self.templates = templates
        self.templates_uuid = templates_uuid
        self.templates_name = templates_name
        self.templates_cluster_type = templates_cluster_type
        self.templates_engine_version = templates_engine_version
        self.templates_description = templates_description
        self.templates_type = templates_type
        self.templates_parameter_count = templates_parameter_count
        self.templates_need_restart = templates_need_restart
        self.templates_create_time = templates_create_time
        self.templates_last_modify = templates_last_modify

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
        if self.templates is not None:
            result['templates'] = self.templates
        if self.templates_uuid is not None:
            result['templates[].uuid'] = self.templates_uuid
        if self.templates_name is not None:
            result['templates[].name'] = self.templates_name
        if self.templates_cluster_type is not None:
            result['templates[].clusterType'] = self.templates_cluster_type
        if self.templates_engine_version is not None:
            result['templates[].engineVersion'] = self.templates_engine_version
        if self.templates_description is not None:
            result['templates[].description'] = self.templates_description
        if self.templates_type is not None:
            result['templates[].type'] = self.templates_type
        if self.templates_parameter_count is not None:
            result['templates[].parameterCount'] = self.templates_parameter_count
        if self.templates_need_restart is not None:
            result['templates[].needRestart'] = self.templates_need_restart
        if self.templates_create_time is not None:
            result['templates[].createTime'] = self.templates_create_time
        if self.templates_last_modify is not None:
            result['templates[].lastModify'] = self.templates_last_modify
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryParameterTemplateListResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('templates') is not None:
            self.templates = m.get('templates')
        if m.get('templates[].uuid') is not None:
            self.templates_uuid = m.get('templates[].uuid')
        if m.get('templates[].name') is not None:
            self.templates_name = m.get('templates[].name')
        if m.get('templates[].clusterType') is not None:
            self.templates_cluster_type = m.get('templates[].clusterType')
        if m.get('templates[].engineVersion') is not None:
            self.templates_engine_version = m.get('templates[].engineVersion')
        if m.get('templates[].description') is not None:
            self.templates_description = m.get('templates[].description')
        if m.get('templates[].type') is not None:
            self.templates_type = m.get('templates[].type')
        if m.get('templates[].parameterCount') is not None:
            self.templates_parameter_count = m.get('templates[].parameterCount')
        if m.get('templates[].needRestart') is not None:
            self.templates_need_restart = m.get('templates[].needRestart')
        if m.get('templates[].createTime') is not None:
            self.templates_create_time = m.get('templates[].createTime')
        if m.get('templates[].lastModify') is not None:
            self.templates_last_modify = m.get('templates[].lastModify')
        return self
