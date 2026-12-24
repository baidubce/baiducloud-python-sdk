"""
RelationResponseConfiguration information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cfc.models.trigger_jwt_config import TriggerJwtConfig

from baiducloud_python_sdk_cfc.models.trigger_bearer_config import TriggerBearerConfig


class RelationResponseConfiguration(AbstractModel):
    """
    RelationResponseConfiguration
    """

    def __init__(
        self,
        name=None,
        group_id=None,
        api_name=None,
        api_id=None,
        group_name=None,
        function_brn=None,
        method=None,
        auth_config=None,
        protocol=None,
        deploy_stage=None,
        stage_tag=None,
        endpoint_prefix=None,
        description=None,
        var_resource_path=None,
        auth_type=None,
        is_binary=None,
        internet_forbidden=None,
        jwt_config=None,
        bearer_config=None,
        brn=None,
        event_type=None,
        resource=None,
        status=None,
        prefix=None,
        suffix=None,
        domains=None,
        domain=None,
        path=None,
        remark=None,
        uuid=None,
        enabled=None,
        input=None,
        schedule_expression=None,
        instance_id=None,
        mcp_service_name=None,
        access_path=None,
        upstream_path=None,
        auth_enabled=None,
        allowed_consumers=None,
        mcp_service_type=None,
        mcp_protocol=None,
        mcp_server_hosts=None,
        create_time=None,
        log_stream_name=None,
        logrecord=None,
        trigger_interval=None,
    ):
        """
        Initialize RelationResponseConfiguration instance.

        :param name: name attribute
        :type name: str (optional)

        :param group_id: API Gateway 分组 ID。创建或更新时须与 Source 中的分组 ID 一致，查询时原样返回。
        :type group_id: str (optional)

        :param api_name: API Gateway 查询返回的 API 名称。写入时使用 Name。
        :type api_name: str (optional)

        :param api_id: API Gateway 查询返回的 API 标识。
        :type api_id: str (optional)

        :param group_name: API Gateway 分组名称。
        :type group_name: str (optional)

        :param function_brn: 目标函数 BRN。API Gateway 从 Target 取得该值。
        :type function_brn: str (optional)

        :param method: method attribute
        :type method: str (optional)

        :param auth_config: API Gateway 的认证方式，支持 ANONYMOUS 和 APP。
        :type auth_config: str (optional)

        :param protocol: API Gateway 使用的请求协议。
        :type protocol: str (optional)

        :param deploy_stage: API Gateway 的目标部署阶段。
        :type deploy_stage: str (optional)

        :param stage_tag: API Gateway 查询返回的已部署阶段标签列表。
        :type stage_tag: List[str] (optional)

        :param endpoint_prefix: 触发器的访问域名前缀。
        :type endpoint_prefix: str (optional)

        :param description: 网关接口或服务描述。
        :type description: str (optional)

        :param var_resource_path: HTTP 或 API Gateway 的请求路径。
        :type var_resource_path: str (optional)

        :param auth_type: HTTP 触发器的认证方式。根据认证方式填写 JwtConfig 或 BearerConfig。
        :type auth_type: str (optional)

        :param is_binary: HTTP 触发器是否按二进制处理输入。
        :type is_binary: bool (optional)

        :param internet_forbidden: HTTP 触发器是否禁止公网访问。
        :type internet_forbidden: bool (optional)

        :param jwt_config: jwt_config attribute
        :type jwt_config: TriggerJwtConfig (optional)

        :param bearer_config: bearer_config attribute
        :type bearer_config: TriggerBearerConfig (optional)

        :param brn: HTTP 触发器或定时规则的 BRN。
        :type brn: str (optional)

        :param event_type: 按触发源填写。BOS 使用字符串数组，CDN 和 CFC Edge 使用单个字符串。请直接传事件类型或数组。
        :type event_type: object (optional)

        :param resource: BOS 事件对应的资源范围。
        :type resource: str (optional)

        :param status: BOS 或 CDN 触发器的状态。
        :type status: str (optional)

        :param prefix: BOS 对象键的前缀筛选条件。
        :type prefix: str (optional)

        :param suffix: BOS 对象键的后缀筛选条件。
        :type suffix: str (optional)

        :param domains: CDN 触发域名或 AI 网关的自定义域名列表。
        :type domains: List[str] (optional)

        :param domain: CFC Edge 触发域名。
        :type domain: str (optional)

        :param path: CFC Edge 触发路径。
        :type path: str (optional)

        :param remark: 触发器备注。
        :type remark: str (optional)

        :param uuid: 定时触发器规则的唯一标识。查询时可从 Data.UUID 读取，更新时使用外层 RelationId。
        :type uuid: str (optional)

        :param enabled: 定时触发器的启用状态，取值为字符串 Enabled 或 Disabled。
        :type enabled: str (optional)

        :param input: 定时触发器传递给函数的事件文本。
        :type input: str (optional)

        :param schedule_expression: 定时触发规则，支持 cron 和 rate 表达式。
        :type schedule_expression: str (optional)

        :param instance_id: AI 网关实例 ID。
        :type instance_id: str (optional)

        :param mcp_service_name: AI 网关的 MCP 服务名称。
        :type mcp_service_name: str (optional)

        :param access_path: AI 网关对外提供服务的路径，同一实例内唯一。
        :type access_path: str (optional)

        :param upstream_path: 函数实例中提供服务的路径。
        :type upstream_path: str (optional)

        :param auth_enabled: AI 网关是否启用认证。
        :type auth_enabled: bool (optional)

        :param allowed_consumers: AI 网关允许访问服务的消费者列表。
        :type allowed_consumers: List[str] (optional)

        :param mcp_service_type: MCP 服务类型。
        :type mcp_service_type: str (optional)

        :param mcp_protocol: MCP 服务传输协议。
        :type mcp_protocol: str (optional)

        :param mcp_server_hosts: AI 网关查询返回的 MCP 服务主机列表。
        :type mcp_server_hosts: List[str] (optional)

        :param create_time: AI 网关服务的创建时间。
        :type create_time: str (optional)

        :param log_stream_name: BLS 日志流名称。
        :type log_stream_name: str (optional)

        :param logrecord: BLS 日志集标识。
        :type logrecord: str (optional)

        :param trigger_interval: BLS 触发间隔，单位为分钟，按字符串传入。
        :type trigger_interval: str (optional)
        """
        super().__init__()
        self.name = name
        self.group_id = group_id
        self.api_name = api_name
        self.api_id = api_id
        self.group_name = group_name
        self.function_brn = function_brn
        self.method = method
        self.auth_config = auth_config
        self.protocol = protocol
        self.deploy_stage = deploy_stage
        self.stage_tag = stage_tag
        self.endpoint_prefix = endpoint_prefix
        self.description = description
        self.var_resource_path = var_resource_path
        self.auth_type = auth_type
        self.is_binary = is_binary
        self.internet_forbidden = internet_forbidden
        self.jwt_config = jwt_config
        self.bearer_config = bearer_config
        self.brn = brn
        self.event_type = event_type
        self.resource = resource
        self.status = status
        self.prefix = prefix
        self.suffix = suffix
        self.domains = domains
        self.domain = domain
        self.path = path
        self.remark = remark
        self.uuid = uuid
        self.enabled = enabled
        self.input = input
        self.schedule_expression = schedule_expression
        self.instance_id = instance_id
        self.mcp_service_name = mcp_service_name
        self.access_path = access_path
        self.upstream_path = upstream_path
        self.auth_enabled = auth_enabled
        self.allowed_consumers = allowed_consumers
        self.mcp_service_type = mcp_service_type
        self.mcp_protocol = mcp_protocol
        self.mcp_server_hosts = mcp_server_hosts
        self.create_time = create_time
        self.log_stream_name = log_stream_name
        self.logrecord = logrecord
        self.trigger_interval = trigger_interval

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
            result['Name'] = self.name
        if self.group_id is not None:
            result['GroupID'] = self.group_id
        if self.api_name is not None:
            result['ApiName'] = self.api_name
        if self.api_id is not None:
            result['ApiID'] = self.api_id
        if self.group_name is not None:
            result['GroupName'] = self.group_name
        if self.function_brn is not None:
            result['FunctionBrn'] = self.function_brn
        if self.method is not None:
            result['Method'] = self.method
        if self.auth_config is not None:
            result['AuthConfig'] = self.auth_config
        if self.protocol is not None:
            result['Protocol'] = self.protocol
        if self.deploy_stage is not None:
            result['DeployStage'] = self.deploy_stage
        if self.stage_tag is not None:
            result['StageTag'] = self.stage_tag
        if self.endpoint_prefix is not None:
            result['EndpointPrefix'] = self.endpoint_prefix
        if self.description is not None:
            result['Description'] = self.description
        if self.var_resource_path is not None:
            result['ResourcePath'] = self.var_resource_path
        if self.auth_type is not None:
            result['AuthType'] = self.auth_type
        if self.is_binary is not None:
            result['IsBinary'] = self.is_binary
        if self.internet_forbidden is not None:
            result['InternetForbidden'] = self.internet_forbidden
        if self.jwt_config is not None:
            result['JwtConfig'] = self.jwt_config.to_dict()
        if self.bearer_config is not None:
            result['BearerConfig'] = self.bearer_config.to_dict()
        if self.brn is not None:
            result['Brn'] = self.brn
        if self.event_type is not None:
            result['EventType'] = self.event_type
        if self.resource is not None:
            result['Resource'] = self.resource
        if self.status is not None:
            result['Status'] = self.status
        if self.prefix is not None:
            result['Prefix'] = self.prefix
        if self.suffix is not None:
            result['Suffix'] = self.suffix
        if self.domains is not None:
            result['Domains'] = self.domains
        if self.domain is not None:
            result['Domain'] = self.domain
        if self.path is not None:
            result['Path'] = self.path
        if self.remark is not None:
            result['Remark'] = self.remark
        if self.uuid is not None:
            result['UUID'] = self.uuid
        if self.enabled is not None:
            result['Enabled'] = self.enabled
        if self.input is not None:
            result['Input'] = self.input
        if self.schedule_expression is not None:
            result['ScheduleExpression'] = self.schedule_expression
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id
        if self.mcp_service_name is not None:
            result['McpServiceName'] = self.mcp_service_name
        if self.access_path is not None:
            result['AccessPath'] = self.access_path
        if self.upstream_path is not None:
            result['UpstreamPath'] = self.upstream_path
        if self.auth_enabled is not None:
            result['AuthEnabled'] = self.auth_enabled
        if self.allowed_consumers is not None:
            result['AllowedConsumers'] = self.allowed_consumers
        if self.mcp_service_type is not None:
            result['McpServiceType'] = self.mcp_service_type
        if self.mcp_protocol is not None:
            result['McpProtocol'] = self.mcp_protocol
        if self.mcp_server_hosts is not None:
            result['McpServerHosts'] = self.mcp_server_hosts
        if self.create_time is not None:
            result['CreateTime'] = self.create_time
        if self.log_stream_name is not None:
            result['LogStreamName'] = self.log_stream_name
        if self.logrecord is not None:
            result['Logrecord'] = self.logrecord
        if self.trigger_interval is not None:
            result['TriggerInterval'] = self.trigger_interval
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RelationResponseConfiguration

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')
        if m.get('GroupID') is not None:
            self.group_id = m.get('GroupID')
        if m.get('ApiName') is not None:
            self.api_name = m.get('ApiName')
        if m.get('ApiID') is not None:
            self.api_id = m.get('ApiID')
        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')
        if m.get('FunctionBrn') is not None:
            self.function_brn = m.get('FunctionBrn')
        if m.get('Method') is not None:
            self.method = m.get('Method')
        if m.get('AuthConfig') is not None:
            self.auth_config = m.get('AuthConfig')
        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')
        if m.get('DeployStage') is not None:
            self.deploy_stage = m.get('DeployStage')
        if m.get('StageTag') is not None:
            self.stage_tag = m.get('StageTag')
        if m.get('EndpointPrefix') is not None:
            self.endpoint_prefix = m.get('EndpointPrefix')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('ResourcePath') is not None:
            self.var_resource_path = m.get('ResourcePath')
        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')
        if m.get('IsBinary') is not None:
            self.is_binary = m.get('IsBinary')
        if m.get('InternetForbidden') is not None:
            self.internet_forbidden = m.get('InternetForbidden')
        if m.get('JwtConfig') is not None:
            self.jwt_config = TriggerJwtConfig().from_dict(m.get('JwtConfig'))
        if m.get('BearerConfig') is not None:
            self.bearer_config = TriggerBearerConfig().from_dict(m.get('BearerConfig'))
        if m.get('Brn') is not None:
            self.brn = m.get('Brn')
        if m.get('EventType') is not None:
            self.event_type = m.get('EventType')
        if m.get('Resource') is not None:
            self.resource = m.get('Resource')
        if m.get('Status') is not None:
            self.status = m.get('Status')
        if m.get('Prefix') is not None:
            self.prefix = m.get('Prefix')
        if m.get('Suffix') is not None:
            self.suffix = m.get('Suffix')
        if m.get('Domains') is not None:
            self.domains = m.get('Domains')
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')
        if m.get('Path') is not None:
            self.path = m.get('Path')
        if m.get('Remark') is not None:
            self.remark = m.get('Remark')
        if m.get('UUID') is not None:
            self.uuid = m.get('UUID')
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')
        if m.get('Input') is not None:
            self.input = m.get('Input')
        if m.get('ScheduleExpression') is not None:
            self.schedule_expression = m.get('ScheduleExpression')
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')
        if m.get('McpServiceName') is not None:
            self.mcp_service_name = m.get('McpServiceName')
        if m.get('AccessPath') is not None:
            self.access_path = m.get('AccessPath')
        if m.get('UpstreamPath') is not None:
            self.upstream_path = m.get('UpstreamPath')
        if m.get('AuthEnabled') is not None:
            self.auth_enabled = m.get('AuthEnabled')
        if m.get('AllowedConsumers') is not None:
            self.allowed_consumers = m.get('AllowedConsumers')
        if m.get('McpServiceType') is not None:
            self.mcp_service_type = m.get('McpServiceType')
        if m.get('McpProtocol') is not None:
            self.mcp_protocol = m.get('McpProtocol')
        if m.get('McpServerHosts') is not None:
            self.mcp_server_hosts = m.get('McpServerHosts')
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')
        if m.get('LogStreamName') is not None:
            self.log_stream_name = m.get('LogStreamName')
        if m.get('Logrecord') is not None:
            self.logrecord = m.get('Logrecord')
        if m.get('TriggerInterval') is not None:
            self.trigger_interval = m.get('TriggerInterval')
        return self
