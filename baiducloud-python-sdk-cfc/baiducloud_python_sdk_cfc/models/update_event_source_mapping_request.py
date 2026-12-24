"""
Request entity for UpdateEventSourceMappingRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateEventSourceMappingRequest(AbstractModel):
    """
    Request entity for UpdateEventSourceMappingRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        uuid,
        batch_size,
        enabled=None,
        function_name=None,
        event_source_brn=None,
        type=None,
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
        Initialize UpdateEventSourceMappingRequest request entity.

        :param uuid: uuid parameter
        :type uuid: str (required)

        :param batch_size: 单批消费的最大消息数。RocketMQ 为 1 至 32，其他类型为 1 至 1000。
        :type batch_size: int (required)

        :param enabled: 是否启用。省略时保持原设置。
        :type enabled: bool (optional)

        :param function_name: 新的函数名称或函数 BRN。省略时保留原函数。DataHub 必须提供完整配置。
        :type function_name: str (optional)

        :param event_source_brn: 事件源标识。DataHub 根据 Pipe 配置生成该值。
        :type event_source_brn: str (optional)

        :param type: 用于校验 BatchSize 的事件源类型。更新 RocketMQ 映射时传 rocketmq。
        :type type: str (optional)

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
        self.uuid = uuid
        self.batch_size = batch_size
        self.enabled = enabled
        self.function_name = function_name
        self.event_source_brn = event_source_brn
        self.type = type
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
        if self.batch_size is not None:
            result['BatchSize'] = self.batch_size
        if self.enabled is not None:
            result['Enabled'] = self.enabled
        if self.function_name is not None:
            result['FunctionName'] = self.function_name
        if self.event_source_brn is not None:
            result['EventSourceBrn'] = self.event_source_brn
        if self.type is not None:
            result['Type'] = self.type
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
        :rtype: UpdateEventSourceMappingRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('UUID') is not None:
            self.uuid = m.get('UUID')
        if m.get('BatchSize') is not None:
            self.batch_size = m.get('BatchSize')
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('EventSourceBrn') is not None:
            self.event_source_brn = m.get('EventSourceBrn')
        if m.get('Type') is not None:
            self.type = m.get('Type')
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
