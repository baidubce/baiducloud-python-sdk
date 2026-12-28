"""
ExperimentModelParameters information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExperimentModelParameters(AbstractModel):
    """
    ExperimentModelParameters
    """

    def __init__(
        self,
        temperature=None,
        top_p=None,
        presence_penalty=None,
        frequency_penalty=None,
        max_tokens=None,
        top_k=None,
        stop_sequences=None,
    ):
        """
        Initialize ExperimentModelParameters instance.

        :param temperature: 采样温度。
        :type temperature: float (optional)

        :param top_p: 核采样的累积概率阈值。
        :type top_p: float (optional)

        :param presence_penalty: 新增主题的惩罚系数。
        :type presence_penalty: float (optional)

        :param frequency_penalty: 重复内容的频率惩罚系数。
        :type frequency_penalty: float (optional)

        :param max_tokens: 单次生成的最大 Token 数。
        :type max_tokens: int (optional)

        :param top_k: 每步采样保留的候选数量。
        :type top_k: int (optional)

        :param stop_sequences: 触发停止生成的字符串列表。
        :type stop_sequences: List[str] (optional)
        """
        super().__init__()
        self.temperature = temperature
        self.top_p = top_p
        self.presence_penalty = presence_penalty
        self.frequency_penalty = frequency_penalty
        self.max_tokens = max_tokens
        self.top_k = top_k
        self.stop_sequences = stop_sequences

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
        if self.temperature is not None:
            result['temperature'] = self.temperature
        if self.top_p is not None:
            result['topP'] = self.top_p
        if self.presence_penalty is not None:
            result['presencePenalty'] = self.presence_penalty
        if self.frequency_penalty is not None:
            result['frequencyPenalty'] = self.frequency_penalty
        if self.max_tokens is not None:
            result['maxTokens'] = self.max_tokens
        if self.top_k is not None:
            result['topK'] = self.top_k
        if self.stop_sequences is not None:
            result['stopSequences'] = self.stop_sequences
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentModelParameters

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('temperature') is not None:
            self.temperature = m.get('temperature')
        if m.get('topP') is not None:
            self.top_p = m.get('topP')
        if m.get('presencePenalty') is not None:
            self.presence_penalty = m.get('presencePenalty')
        if m.get('frequencyPenalty') is not None:
            self.frequency_penalty = m.get('frequencyPenalty')
        if m.get('maxTokens') is not None:
            self.max_tokens = m.get('maxTokens')
        if m.get('topK') is not None:
            self.top_k = m.get('topK')
        if m.get('stopSequences') is not None:
            self.stop_sequences = m.get('stopSequences')
        return self
