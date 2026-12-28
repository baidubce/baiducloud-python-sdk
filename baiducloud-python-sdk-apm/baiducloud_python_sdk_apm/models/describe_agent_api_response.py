"""
Response model for DescribeAgentApiResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.agent_api_private_network import AgentApiPrivateNetwork
from baiducloud_python_sdk_apm.models.agent_api_header import AgentApiHeader


class DescribeAgentApiResponse(BceResponse):
    """
    DescribeAgentApiResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        id=None,
        name=None,
        description=None,
        endpoint=None,
        network_type=None,
        private_network=None,
        headers=None,
        max_requests_per_second=None,
        timeout_milli_seconds=None,
        max_retries=None,
        created_timestamp=None,
        updated_timestamp=None,
    ):
        """
        Initialize DescribeAgentApiResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param id: Agent 服务 ID。
        :type id: str (optional)

        :param name: Agent 服务名称，不能为空或仅包含空白。
        :type name: str (optional)

        :param description: 服务用途说明。
        :type description: str (optional)

        :param endpoint: 包含主机名的 HTTP 或 HTTPS 地址。端口范围为 1 至 65535，默认分别为 80 和 443。
        :type endpoint: str (optional)

        :param network_type: 网络类型。PUBLIC 表示公网，PRIVATE 表示 VPC 私网。
        :type network_type: str (optional)

        :param private_network: private_network field
        :type private_network: AgentApiPrivateNetwork (optional)

        :param headers: 调用 Agent 时附加的 HTTP 请求头。
        :type headers: List[AgentApiHeader] (optional)

        :param max_requests_per_second: 每秒最大请求数，不能为负数。默认 0，表示不限速。
        :type max_requests_per_second: int (optional)

        :param timeout_milli_seconds: 单次请求超时时间，单位为毫秒，必须大于 0。
        :type timeout_milli_seconds: int (optional)

        :param max_retries: 最大重试次数，不能为负数。默认 0，表示不重试。
        :type max_retries: int (optional)

        :param created_timestamp: 创建时间，UTC。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，UTC。
        :type updated_timestamp: str (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.id = id
        self.name = name
        self.description = description
        self.endpoint = endpoint
        self.network_type = network_type
        self.private_network = private_network
        self.headers = headers
        self.max_requests_per_second = max_requests_per_second
        self.timeout_milli_seconds = timeout_milli_seconds
        self.max_retries = max_retries
        self.created_timestamp = created_timestamp
        self.updated_timestamp = updated_timestamp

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
        if self.success is not None:
            result['success'] = self.success
        if self.code is not None:
            result['code'] = self.code
        if self.message is not None:
            result['message'] = self.message
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint
        if self.network_type is not None:
            result['networkType'] = self.network_type
        if self.private_network is not None:
            result['privateNetwork'] = self.private_network.to_dict()
        if self.headers is not None:
            result['headers'] = [i.to_dict() for i in self.headers]
        if self.max_requests_per_second is not None:
            result['maxRequestsPerSecond'] = self.max_requests_per_second
        if self.timeout_milli_seconds is not None:
            result['timeoutMilliSeconds'] = self.timeout_milli_seconds
        if self.max_retries is not None:
            result['maxRetries'] = self.max_retries
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeAgentApiResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')
        if m.get('networkType') is not None:
            self.network_type = m.get('networkType')
        if m.get('privateNetwork') is not None:
            self.private_network = AgentApiPrivateNetwork().from_dict(m.get('privateNetwork'))
        if m.get('headers') is not None:
            self.headers = [AgentApiHeader().from_dict(i) for i in m.get('headers')]
        if m.get('maxRequestsPerSecond') is not None:
            self.max_requests_per_second = m.get('maxRequestsPerSecond')
        if m.get('timeoutMilliSeconds') is not None:
            self.timeout_milli_seconds = m.get('timeoutMilliSeconds')
        if m.get('maxRetries') is not None:
            self.max_retries = m.get('maxRetries')
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        return self
