"""
Request entity for CreateAgentRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_agentworks.models.metadata import Metadata
from baiducloud_python_sdk_agentworks.models.spec import Spec


class CreateAgentRequest(AbstractModel):
    """
    Request entity for CreateAgentRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, metadata, spec):
        """
        Initialize CreateAgentRequest request entity.

        :param metadata: metadata parameter
        :type metadata: Metadata (required)

        :param spec: spec parameter
        :type spec: Spec (required)
        """
        super().__init__()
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
        :rtype: CreateAgentRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('metadata') is not None:
            self.metadata = Metadata().from_dict(m.get('metadata'))
        if m.get('spec') is not None:
            self.spec = Spec().from_dict(m.get('spec'))
        return self
