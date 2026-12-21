"""
Request entity for UpdateAgentRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_agentworks.models.metadata import Metadata
from baiducloud_python_sdk_agentworks.models.spec import Spec


class UpdateAgentRequest(AbstractModel):
    """
    Request entity for UpdateAgentRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, metadata, spec, agent_id=None):
        """
        Initialize UpdateAgentRequest request entity.

        :param agent_id: agent_id parameter
        :type agent_id: str (optional)

        :param metadata: metadata parameter
        :type metadata: Metadata (required)

        :param spec: spec parameter
        :type spec: Spec (required)
        """
        super().__init__()
        self.agent_id = agent_id
        self.metadata = metadata
        self.spec = spec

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
        if self.agent_id is not None:
            result['agentId'] = self.agent_id
        if self.metadata is not None:
            result['metadata'] = self.metadata.to_dict()
        if self.spec is not None:
            result['spec'] = self.spec.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateAgentRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        if m.get('metadata') is not None:
            self.metadata = Metadata().from_dict(m.get('metadata'))
        if m.get('spec') is not None:
            self.spec = Spec().from_dict(m.get('spec'))
        return self
