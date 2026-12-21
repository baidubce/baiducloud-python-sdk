"""
AgentDef information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_agentworks.models.metadata import Metadata

from baiducloud_python_sdk_agentworks.models.spec import Spec


class AgentDef(AbstractModel):
    """
    AgentDef
    """

    def __init__(self, metadata=None, spec=None):
        """
        Initialize AgentDef instance.

        :param metadata: metadata attribute
        :type metadata: Metadata (optional)

        :param spec: spec attribute
        :type spec: Spec (optional)
        """
        super().__init__()
        self.metadata = metadata
        self.spec = spec

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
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
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AgentDef

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('metadata') is not None:
            self.metadata = Metadata().from_dict(m.get('metadata'))
        if m.get('spec') is not None:
            self.spec = Spec().from_dict(m.get('spec'))
        return self
