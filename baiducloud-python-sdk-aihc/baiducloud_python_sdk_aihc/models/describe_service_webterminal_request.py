"""
Request entity for DescribeServiceWebterminalRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeServiceWebterminalRequest(AbstractModel):
    """
    Request entity for DescribeServiceWebterminalRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        service_id,
        instance_id,
        resource_pool_id,
        queue,
        resource_pool_type=None,
        command_type=None,
        handshake_timeout_second=None,
        ping_timeout_second=None,
    ):
        """
        Initialize DescribeServiceWebterminalRequest request entity.

        :param service_id: 服务ID
        :type service_id: str (required)

        :param instance_id: 实例ID，即拉取服务pod列表返回的instanceId
        :type instance_id: str (required)

        :param resource_pool_id: 自运维资源池传资源池ID（示例：cce-example），全托管资源池传aihc-serverless
        :type resource_pool_id: str (required)

        :param queue: 服务所属队列，自运维资源池填队列名称，全托管资源池填队列ID
        :type queue: str (required)

        :param resource_pool_type: resource_pool_type parameter
        :type resource_pool_type: str (optional)

        :param command_type: 终端使用的shell，bash或sh，默认bash
        :type command_type: str (optional)

        :param handshake_timeout_second: 连接超时，仅在建立连接时使用，单位秒，不填或为0时默认30，取值范围30～9999
        :type handshake_timeout_second: int (optional)

        :param ping_timeout_second: 心跳超时，单位秒，不填或为0时默认900，取值范围30～3600
        :type ping_timeout_second: int (optional)
        """
        super().__init__()
        self.service_id = service_id
        self.instance_id = instance_id
        self.resource_pool_id = resource_pool_id
        self.queue = queue
        self.resource_pool_type = resource_pool_type
        self.command_type = command_type
        self.handshake_timeout_second = handshake_timeout_second
        self.ping_timeout_second = ping_timeout_second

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
        if self.service_id is not None:
            result['serviceId'] = self.service_id
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.resource_pool_id is not None:
            result['resourcePoolId'] = self.resource_pool_id
        if self.queue is not None:
            result['queue'] = self.queue
        if self.resource_pool_type is not None:
            result['resourcePoolType'] = self.resource_pool_type
        if self.command_type is not None:
            result['commandType'] = self.command_type
        if self.handshake_timeout_second is not None:
            result['handshakeTimeoutSecond'] = self.handshake_timeout_second
        if self.ping_timeout_second is not None:
            result['pingTimeoutSecond'] = self.ping_timeout_second
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeServiceWebterminalRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('resourcePoolId') is not None:
            self.resource_pool_id = m.get('resourcePoolId')
        if m.get('queue') is not None:
            self.queue = m.get('queue')
        if m.get('resourcePoolType') is not None:
            self.resource_pool_type = m.get('resourcePoolType')
        if m.get('commandType') is not None:
            self.command_type = m.get('commandType')
        if m.get('handshakeTimeoutSecond') is not None:
            self.handshake_timeout_second = m.get('handshakeTimeoutSecond')
        if m.get('pingTimeoutSecond') is not None:
            self.ping_timeout_second = m.get('pingTimeoutSecond')
        return self
