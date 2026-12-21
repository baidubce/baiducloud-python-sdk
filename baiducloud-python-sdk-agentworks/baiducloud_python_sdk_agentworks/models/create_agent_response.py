"""
Request entity for CreateAgentResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CreateAgentResponse(BceResponse):
    """
    CreateAgentResponse
    """

    def __init__(self, agent_id=None, agent_name=None, version=None, harness_type=None, status=None):
        """
        Initialize CreateAgentResponse response.

        :param agent_id: 平台分配的资源 ID，ag- 前缀。
        :type agent_id: str (optional)

        :param agent_name: Agent 名称。
        :type agent_name: str (optional)

        :param version: 配置版本号，服务端自增。
        :type version: int (optional)

        :param harness_type: 内核类型。
        :type harness_type: str (optional)

        :param status: Agent 状态：creating、created、failed、deleting。
        :type status: str (optional)
        """
        super().__init__()
        self.agent_id = agent_id
        self.agent_name = agent_name
        self.version = version
        self.harness_type = harness_type
        self.status = status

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
        if self.agent_id is not None:
            result['agentId'] = self.agent_id
        if self.agent_name is not None:
            result['agentName'] = self.agent_name
        if self.version is not None:
            result['version'] = self.version
        if self.harness_type is not None:
            result['harnessType'] = self.harness_type
        if self.status is not None:
            result['status'] = self.status
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateAgentResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        if m.get('agentName') is not None:
            self.agent_name = m.get('agentName')
        if m.get('version') is not None:
            self.version = m.get('version')
        if m.get('harnessType') is not None:
            self.harness_type = m.get('harnessType')
        if m.get('status') is not None:
            self.status = m.get('status')
        return self
