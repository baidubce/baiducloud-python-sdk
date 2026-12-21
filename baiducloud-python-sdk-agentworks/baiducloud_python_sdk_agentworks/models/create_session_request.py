"""
Request entity for CreateSessionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateSessionRequest(AbstractModel):
    """
    Request entity for CreateSessionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, agent_name, env_vars=None, file_ids=None):
        """
        Initialize CreateSessionRequest request entity.

        :param agent_name: Agent Def 名称。
        :type agent_name: str (required)

        :param env_vars: env_vars parameter
        :type env_vars: Dict[str, str] (optional)

        :param file_ids: file_ids parameter
        :type file_ids: List[str] (optional)
        """
        super().__init__()
        self.agent_name = agent_name
        self.env_vars = env_vars
        self.file_ids = file_ids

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
        if self.env_vars is not None:
            result['envVars'] = self.env_vars
        if self.file_ids is not None:
            result['fileIds'] = self.file_ids
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateSessionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('agentName') is not None:
            self.agent_name = m.get('agentName')
        if m.get('envVars') is not None:
            self.env_vars = m.get('envVars')
        if m.get('fileIds') is not None:
            self.file_ids = m.get('fileIds')
        return self
