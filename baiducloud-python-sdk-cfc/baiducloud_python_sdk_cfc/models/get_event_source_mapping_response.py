"""
Response model for GetEventSourceMappingResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GetEventSourceMappingResponse(BceResponse):
    """
    GetEventSourceMappingResponse
    """

    def __init__(
        self,
        uuid=None,
        batch_size=None,
        function_brn=None,
        function_arn=None,
        event_source_brn=None,
        event_source_arn=None,
        type=None,
        function_name=None,
        starting_position=None,
        state=None,
        state_transition_reason=None,
        last_processing_result=None,
        last_modified=None,
        workspace_id=None,
        cluster_id=None,
        consumer_group_id=None,
        meta_host_endpoint=None,
        meta_host_port=None,
        cluster_name=None,
        pipe_name=None,
        pipelet_num=None,
        start_point=None,
        acl_name=None,
        auth_mode=None,
    ):
        """
        Initialize GetEventSourceMappingResponse response.

        :param uuid: 事件源映射唯一标识。
        :type uuid: str (optional)

        :param batch_size: 单批消费的最大消息数。
        :type batch_size: int (optional)

        :param function_brn: 所关联函数的 BRN。
        :type function_brn: str (optional)

        :param function_arn: 所关联函数的 ARN，值与 FunctionBrn 一致。
        :type function_arn: str (optional)

        :param event_source_brn: 事件源标识，如消息主题。
        :type event_source_brn: str (optional)

        :param event_source_arn: 事件源 ARN，值与 EventSourceBrn 一致。
        :type event_source_arn: str (optional)

        :param type: 事件源类型。
        :type type: str (optional)

        :param function_name: 所关联函数的名称。
        :type function_name: str (optional)

        :param starting_position: 消费起点。部分事件源类型会省略。
        :type starting_position: str (optional)

        :param state: 映射状态，取值 Enabled 或 Disabled。
        :type state: str (optional)

        :param state_transition_reason: 状态变化原因。
        :type state_transition_reason: str (optional)

        :param last_processing_result: 最近一次处理结果。
        :type last_processing_result: str (optional)

        :param last_modified: 最近修改时间，使用 RFC 3339 格式。
        :type last_modified: str (optional)

        :param workspace_id: 关联的工作空间 ID。
        :type workspace_id: str (optional)

        :param cluster_id: 消息服务集群 ID。
        :type cluster_id: str (optional)

        :param consumer_group_id: 消费组 ID。
        :type consumer_group_id: str (optional)

        :param meta_host_endpoint: DataHub 的 MetaHost 接入点。
        :type meta_host_endpoint: str (optional)

        :param meta_host_port: DataHub 的 MetaHost 端口。
        :type meta_host_port: int (optional)

        :param cluster_name: DataHub 集群名称。
        :type cluster_name: str (optional)

        :param pipe_name: DataHub Pipe 名称。
        :type pipe_name: str (optional)

        :param pipelet_num: DataHub 订阅的 Pipelet 数量。范围为 1 至 100。
        :type pipelet_num: int (optional)

        :param start_point: DataHub 起始消费位置。-1 为最新消息，-2 为最早消息，也可传正整数消息 ID。
        :type start_point: int (optional)

        :param acl_name: DataHub ACL 用户名。
        :type acl_name: str (optional)

        :param auth_mode: RocketMQ 认证方式，取值 acl 或 none。其他类型返回空字符串。
        :type auth_mode: str (optional)
        """
        super().__init__()
        self.uuid = uuid
        self.batch_size = batch_size
        self.function_brn = function_brn
        self.function_arn = function_arn
        self.event_source_brn = event_source_brn
        self.event_source_arn = event_source_arn
        self.type = type
        self.function_name = function_name
        self.starting_position = starting_position
        self.state = state
        self.state_transition_reason = state_transition_reason
        self.last_processing_result = last_processing_result
        self.last_modified = last_modified
        self.workspace_id = workspace_id
        self.cluster_id = cluster_id
        self.consumer_group_id = consumer_group_id
        self.meta_host_endpoint = meta_host_endpoint
        self.meta_host_port = meta_host_port
        self.cluster_name = cluster_name
        self.pipe_name = pipe_name
        self.pipelet_num = pipelet_num
        self.start_point = start_point
        self.acl_name = acl_name
        self.auth_mode = auth_mode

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
        if self.uuid is not None:
            result['UUID'] = self.uuid
        if self.batch_size is not None:
            result['BatchSize'] = self.batch_size
        if self.function_brn is not None:
            result['FunctionBrn'] = self.function_brn
        if self.function_arn is not None:
            result['FunctionArn'] = self.function_arn
        if self.event_source_brn is not None:
            result['EventSourceBrn'] = self.event_source_brn
        if self.event_source_arn is not None:
            result['EventSourceArn'] = self.event_source_arn
        if self.type is not None:
            result['Type'] = self.type
        if self.function_name is not None:
            result['FunctionName'] = self.function_name
        if self.starting_position is not None:
            result['StartingPosition'] = self.starting_position
        if self.state is not None:
            result['State'] = self.state
        if self.state_transition_reason is not None:
            result['StateTransitionReason'] = self.state_transition_reason
        if self.last_processing_result is not None:
            result['LastProcessingResult'] = self.last_processing_result
        if self.last_modified is not None:
            result['LastModified'] = self.last_modified
        if self.workspace_id is not None:
            result['WorkspaceID'] = self.workspace_id
        if self.cluster_id is not None:
            result['clusterID'] = self.cluster_id
        if self.consumer_group_id is not None:
            result['ConsumerGroupId'] = self.consumer_group_id
        if self.meta_host_endpoint is not None:
            result['MetaHostEndpoint'] = self.meta_host_endpoint
        if self.meta_host_port is not None:
            result['MetaHostPort'] = self.meta_host_port
        if self.cluster_name is not None:
            result['ClusterName'] = self.cluster_name
        if self.pipe_name is not None:
            result['PipeName'] = self.pipe_name
        if self.pipelet_num is not None:
            result['PipeletNum'] = self.pipelet_num
        if self.start_point is not None:
            result['StartPoint'] = self.start_point
        if self.acl_name is not None:
            result['ACLName'] = self.acl_name
        if self.auth_mode is not None:
            result['AuthMode'] = self.auth_mode
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetEventSourceMappingResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('UUID') is not None:
            self.uuid = m.get('UUID')
        if m.get('BatchSize') is not None:
            self.batch_size = m.get('BatchSize')
        if m.get('FunctionBrn') is not None:
            self.function_brn = m.get('FunctionBrn')
        if m.get('FunctionArn') is not None:
            self.function_arn = m.get('FunctionArn')
        if m.get('EventSourceBrn') is not None:
            self.event_source_brn = m.get('EventSourceBrn')
        if m.get('EventSourceArn') is not None:
            self.event_source_arn = m.get('EventSourceArn')
        if m.get('Type') is not None:
            self.type = m.get('Type')
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('StartingPosition') is not None:
            self.starting_position = m.get('StartingPosition')
        if m.get('State') is not None:
            self.state = m.get('State')
        if m.get('StateTransitionReason') is not None:
            self.state_transition_reason = m.get('StateTransitionReason')
        if m.get('LastProcessingResult') is not None:
            self.last_processing_result = m.get('LastProcessingResult')
        if m.get('LastModified') is not None:
            self.last_modified = m.get('LastModified')
        if m.get('WorkspaceID') is not None:
            self.workspace_id = m.get('WorkspaceID')
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('ConsumerGroupId') is not None:
            self.consumer_group_id = m.get('ConsumerGroupId')
        if m.get('MetaHostEndpoint') is not None:
            self.meta_host_endpoint = m.get('MetaHostEndpoint')
        if m.get('MetaHostPort') is not None:
            self.meta_host_port = m.get('MetaHostPort')
        if m.get('ClusterName') is not None:
            self.cluster_name = m.get('ClusterName')
        if m.get('PipeName') is not None:
            self.pipe_name = m.get('PipeName')
        if m.get('PipeletNum') is not None:
            self.pipelet_num = m.get('PipeletNum')
        if m.get('StartPoint') is not None:
            self.start_point = m.get('StartPoint')
        if m.get('ACLName') is not None:
            self.acl_name = m.get('ACLName')
        if m.get('AuthMode') is not None:
            self.auth_mode = m.get('AuthMode')
        return self
