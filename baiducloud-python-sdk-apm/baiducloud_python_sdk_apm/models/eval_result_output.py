"""
EvalResultOutput information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalResultOutput(AbstractModel):
    """
    EvalResultOutput
    """

    def __init__(self, custom_outputs=None, explanation=None, process=None):
        """
        Initialize EvalResultOutput instance.

        :param custom_outputs: 按评估器输出定义解析后的自定义输出，JSON字符串。
        :type custom_outputs: str (optional)

        :param explanation: 评估结论的总体说明。
        :type explanation: str (optional)

        :param process: 评估过程说明，method=AGENT_AS_A_JUDGE时为Agent的推理过程。
        :type process: str (optional)
        """
        super().__init__()
        self.custom_outputs = custom_outputs
        self.explanation = explanation
        self.process = process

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
        if self.custom_outputs is not None:
            result['customOutputs'] = self.custom_outputs
        if self.explanation is not None:
            result['explanation'] = self.explanation
        if self.process is not None:
            result['process'] = self.process
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalResultOutput

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('customOutputs') is not None:
            self.custom_outputs = m.get('customOutputs')
        if m.get('explanation') is not None:
            self.explanation = m.get('explanation')
        if m.get('process') is not None:
            self.process = m.get('process')
        return self
