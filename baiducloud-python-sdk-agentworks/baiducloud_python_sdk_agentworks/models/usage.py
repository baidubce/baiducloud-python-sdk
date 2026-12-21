"""
Usage information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Usage(AbstractModel):
    """
    Usage
    """

    def __init__(
        self,
        prompt_tokens=None,
        completion_tokens=None,
        total_tokens=None,
        completion_tokens_details=None,
        completion_tokens_details_reasoning_tokens=None,
        cost_usd=None,
        duration_ms=None,
    ):
        """
        Initialize Usage instance.

        :param prompt_tokens: 输入 token 数。
        :type prompt_tokens: int (optional)

        :param completion_tokens: 输出 token 数。
        :type completion_tokens: int (optional)

        :param total_tokens: 合计 token 数。
        :type total_tokens: int (optional)

        :param completion_tokens_details: 思考 token 明细，已计入 completion_tokens，不额外计费。
        :type completion_tokens_details: object (optional)

        :param completion_tokens_details_reasoning_tokens: 思考 token 数，当前通常为 0，不代表没有思考。
        :type completion_tokens_details_reasoning_tokens: int (optional)

        :param cost_usd: 本轮费用（美元），拿不到时为 0 或省略。
        :type cost_usd: float (optional)

        :param duration_ms: 本轮耗时（毫秒）。
        :type duration_ms: int (optional)
        """
        super().__init__()
        self.prompt_tokens = prompt_tokens
        self.completion_tokens = completion_tokens
        self.total_tokens = total_tokens
        self.completion_tokens_details = completion_tokens_details
        self.completion_tokens_details_reasoning_tokens = completion_tokens_details_reasoning_tokens
        self.cost_usd = cost_usd
        self.duration_ms = duration_ms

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
        if self.prompt_tokens is not None:
            result['prompt_tokens'] = self.prompt_tokens
        if self.completion_tokens is not None:
            result['completion_tokens'] = self.completion_tokens
        if self.total_tokens is not None:
            result['total_tokens'] = self.total_tokens
        if self.completion_tokens_details is not None:
            result['completion_tokens_details'] = self.completion_tokens_details
        if self.completion_tokens_details_reasoning_tokens is not None:
            result['completion_tokens_details.reasoning_tokens'] = self.completion_tokens_details_reasoning_tokens
        if self.cost_usd is not None:
            result['cost_usd'] = self.cost_usd
        if self.duration_ms is not None:
            result['duration_ms'] = self.duration_ms
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Usage

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('prompt_tokens') is not None:
            self.prompt_tokens = m.get('prompt_tokens')
        if m.get('completion_tokens') is not None:
            self.completion_tokens = m.get('completion_tokens')
        if m.get('total_tokens') is not None:
            self.total_tokens = m.get('total_tokens')
        if m.get('completion_tokens_details') is not None:
            self.completion_tokens_details = m.get('completion_tokens_details')
        if m.get('completion_tokens_details.reasoning_tokens') is not None:
            self.completion_tokens_details_reasoning_tokens = m.get('completion_tokens_details.reasoning_tokens')
        if m.get('cost_usd') is not None:
            self.cost_usd = m.get('cost_usd')
        if m.get('duration_ms') is not None:
            self.duration_ms = m.get('duration_ms')
        return self
