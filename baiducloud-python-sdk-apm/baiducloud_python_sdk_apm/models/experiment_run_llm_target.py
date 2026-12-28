"""
ExperimentRunLLMTarget information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.experiment_model_parameters import ExperimentModelParameters

from baiducloud_python_sdk_apm.models.prompt_message import PromptMessage


class ExperimentRunLLMTarget(AbstractModel):
    """
    ExperimentRunLLMTarget
    """

    def __init__(self, id=None, name=None, model_parameters=None, prompt_template=None):
        """
        Initialize ExperimentRunLLMTarget instance.

        :param id: 目标模型服务 ID。
        :type id: str (optional)

        :param name: 目标模型服务名称。
        :type name: str (optional)

        :param model_parameters: model_parameters attribute
        :type model_parameters: ExperimentModelParameters (optional)

        :param prompt_template: 实验运行时的提示词模板。仅在实验目标为大模型且已配置模板时返回，消息顺序与运行时一致。
        :type prompt_template: List[PromptMessage] (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.model_parameters = model_parameters
        self.prompt_template = prompt_template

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
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.model_parameters is not None:
            result['modelParameters'] = self.model_parameters.to_dict()
        if self.prompt_template is not None:
            result['promptTemplate'] = [i.to_dict() for i in self.prompt_template]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentRunLLMTarget

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('modelParameters') is not None:
            self.model_parameters = ExperimentModelParameters().from_dict(m.get('modelParameters'))
        if m.get('promptTemplate') is not None:
            self.prompt_template = [PromptMessage().from_dict(i) for i in m.get('promptTemplate')]
        return self
