"""
Request entity for QueryAgentDetailsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryAgentDetailsRequest(AbstractModel):
    """
    Request entity for QueryAgentDetailsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, agent_name=None, agent_id=None):
        """
        Initialize QueryAgentDetailsRequest request entity.

        :param agent_name: Agent 名称寻址，与 agentId 至少传一个。
        :type agent_name: str (optional)

        :param agent_id: 资源 ID 寻址（ag- 前缀），与 agentName 至少传一个。
        :type agent_id: str (optional)
        """
        super().__init__()
        self.agent_name = agent_name
        self.agent_id = agent_id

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
        if self.agent_name is not None:
            result['agentName'] = self.agent_name
        if self.agent_id is not None:
            result['agentId'] = self.agent_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryAgentDetailsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('agentName') is not None:
            self.agent_name = m.get('agentName')
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        return self
