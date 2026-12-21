"""
Request entity for DeleteAgentResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DeleteAgentResponse(BceResponse):
    """
    DeleteAgentResponse
    """

    def __init__(self, agent_id=None, agent_name=None):
        """
        Initialize DeleteAgentResponse response.

        :param agent_id: 被删除记录的资源 ID。
        :type agent_id: str (optional)

        :param agent_name: 被删除记录的名称。
        :type agent_name: str (optional)
        """
        super().__init__()
        self.agent_id = agent_id
        self.agent_name = agent_name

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
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeleteAgentResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        if m.get('agentName') is not None:
            self.agent_name = m.get('agentName')
        return self
