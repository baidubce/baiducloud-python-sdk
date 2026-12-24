"""
Request entity for CreateEventSourceMappingRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateEventSourceMappingRequest(AbstractModel):
    """
    Request entity for CreateEventSourceMappingRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        function_name,
        batch_size,
        event_source_brn=None,
        starting_position=None,
        enabled=None,
        type=None,
        starting_position_timestamp=None,
        cluster_id=None,
        consumer_group_id=None,
        user_name=None,
        password=None,
        meta_host_endpoint=None,
        meta_host_port=None,
        cluster_name=None,
        pipe_name=None,
        pipelet_num=None,
        start_point=None,
        acl_name=None,
        acl_password=None,
    ):
        """
        Initialize CreateEventSourceMappingRequest request entity.

        :param function_name: 函数名称或函数 BRN。
        :type function_name: str (required)

        :param event_source_brn: Kafka 或 RocketMQ 消息主题，使用这些事件源时必填。
        :type event_source_brn: str (optional)

        :param starting_position: Kafka 或 RocketMQ 消费起点，使用这些事件源时必填。取值为 LATEST 或 TRIM_HORIZON。
        :type starting_position: str (optional)

        :param batch_size: 单批消费的最大消息数。RocketMQ 为 1 至 32，其他类型为 1 至 1000。
        :type batch_size: int (required)

        :param enabled: 是否启用，默认启用。
        :type enabled: bool (optional)

        :param type: 事件源类型，如 bms、exclusive_kafka、rocketmq 或 datahub_topic。
        :type type: str (optional)

        :param starting_position_timestamp: 可选时间字段，JSON 值使用 RFC 3339 格式。消费起点由 StartingPosition 指定。
        :type starting_position_timestamp: str (optional)

        :param cluster_id: 集群 ID。专享 Kafka 和 RocketMQ 需指定。
        :type cluster_id: str (optional)

        :param consumer_group_id: RocketMQ 消费组 ID。使用 RocketMQ 时必填。
        :type consumer_group_id: str (optional)

        :param user_name: RocketMQ ACL 用户名。
        :type user_name: str (optional)

        :param password: RocketMQ ACL 密码。
        :type password: str (optional)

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

        :param acl_password: DataHub ACL 密码。
        :type acl_password: str (optional)
        """
        super().__init__()
        self.function_name = function_name
        self.event_source_brn = event_source_brn
        self.starting_position = starting_position
        self.batch_size = batch_size
        self.enabled = enabled
        self.type = type
        self.starting_position_timestamp = starting_position_timestamp
        self.cluster_id = cluster_id
        self.consumer_group_id = consumer_group_id
        self.user_name = user_name
        self.password = password
        self.meta_host_endpoint = meta_host_endpoint
        self.meta_host_port = meta_host_port
        self.cluster_name = cluster_name
        self.pipe_name = pipe_name
        self.pipelet_num = pipelet_num
        self.start_point = start_point
        self.acl_name = acl_name
        self.acl_password = acl_password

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
        if self.function_name is not None:
            result['FunctionName'] = self.function_name
        if self.event_source_brn is not None:
            result['EventSourceBrn'] = self.event_source_brn
        if self.starting_position is not None:
            result['StartingPosition'] = self.starting_position
        if self.batch_size is not None:
            result['BatchSize'] = self.batch_size
        if self.enabled is not None:
            result['Enabled'] = self.enabled
        if self.type is not None:
            result['Type'] = self.type
        if self.starting_position_timestamp is not None:
            result['StartingPositionTimestamp'] = self.starting_position_timestamp
        if self.cluster_id is not None:
            result['clusterID'] = self.cluster_id
        if self.consumer_group_id is not None:
            result['ConsumerGroupId'] = self.consumer_group_id
        if self.user_name is not None:
            result['UserName'] = self.user_name
        if self.password is not None:
            result['Password'] = self.password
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
        if self.acl_password is not None:
            result['ACLPassword'] = self.acl_password
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateEventSourceMappingRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('EventSourceBrn') is not None:
            self.event_source_brn = m.get('EventSourceBrn')
        if m.get('StartingPosition') is not None:
            self.starting_position = m.get('StartingPosition')
        if m.get('BatchSize') is not None:
            self.batch_size = m.get('BatchSize')
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')
        if m.get('Type') is not None:
            self.type = m.get('Type')
        if m.get('StartingPositionTimestamp') is not None:
            self.starting_position_timestamp = m.get('StartingPositionTimestamp')
        if m.get('clusterID') is not None:
            self.cluster_id = m.get('clusterID')
        if m.get('ConsumerGroupId') is not None:
            self.consumer_group_id = m.get('ConsumerGroupId')
        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')
        if m.get('Password') is not None:
            self.password = m.get('Password')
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
        if m.get('ACLPassword') is not None:
            self.acl_password = m.get('ACLPassword')
        return self
