"""
ExperimentRunTarget information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.experiment_run_target_ref import ExperimentRunTargetRef

from baiducloud_python_sdk_apm.models.experiment_run_llm_target import ExperimentRunLLMTarget


class ExperimentRunTarget(AbstractModel):
    """
    ExperimentRunTarget
    """

    def __init__(self, agent=None, llm=None):
        """
        Initialize ExperimentRunTarget instance.

        :param agent: agent attribute
        :type agent: ExperimentRunTargetRef (optional)

        :param llm: llm attribute
        :type llm: ExperimentRunLLMTarget (optional)
        """
        super().__init__()
        self.agent = agent
        self.llm = llm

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
        if self.agent is not None:
            result['agent'] = self.agent.to_dict()
        if self.llm is not None:
            result['llm'] = self.llm.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentRunTarget

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('agent') is not None:
            self.agent = ExperimentRunTargetRef().from_dict(m.get('agent'))
        if m.get('llm') is not None:
            self.llm = ExperimentRunLLMTarget().from_dict(m.get('llm'))
        return self
