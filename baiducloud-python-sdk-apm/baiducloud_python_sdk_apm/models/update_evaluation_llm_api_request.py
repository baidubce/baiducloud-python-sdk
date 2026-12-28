"""
Request entity for UpdateEvaluationLLMApiRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateEvaluationLLMApiRequest(AbstractModel):
    """
    Request entity for UpdateEvaluationLLMApiRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        id,
        protocol,
        endpoint,
        api_key,
        model_name,
        name=None,
        description=None,
        timeout_seconds=None,
        max_prompt_token_count=None,
        max_completion_token_count=None,
    ):
        """
        Initialize UpdateEvaluationLLMApiRequest request entity.

        :param id: 评估模型服务 ID。
        :type id: str (required)

        :param name: API名称，不传保留原名，传了按新名重新校验唯一性。
        :type name: str (optional)

        :param description: API描述。
        :type description: str (optional)

        :param protocol: 协议，可选项为 OPEN_AI - OpenAI兼容协议。
        :type protocol: str (required)

        :param endpoint: API endpoint，必须以http://或https://开头。
        :type endpoint: str (required)

        :param api_key: 模型服务的访问密钥。请替换为有效的密钥，更新时须重新提供。
        :type api_key: str (required)

        :param model_name: 模型名称。
        :type model_name: str (required)

        :param timeout_seconds: 调用超时阈值，单位为秒，取值(0, 300]，不传或传0取默认值30。
        :type timeout_seconds: float (optional)

        :param max_prompt_token_count: 最大输入token数，必须大于0，不传或传0取默认值4000。
        :type max_prompt_token_count: int (optional)

        :param max_completion_token_count: 最大输出token数，必须大于0，不传或传0取默认值1000。
        :type max_completion_token_count: int (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.description = description
        self.protocol = protocol
        self.endpoint = endpoint
        self.api_key = api_key
        self.model_name = model_name
        self.timeout_seconds = timeout_seconds
        self.max_prompt_token_count = max_prompt_token_count
        self.max_completion_token_count = max_completion_token_count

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
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.protocol is not None:
            result['protocol'] = self.protocol
        if self.endpoint is not None:
            result['endpoint'] = self.endpoint
        if self.api_key is not None:
            result['apiKey'] = self.api_key
        if self.model_name is not None:
            result['modelName'] = self.model_name
        if self.timeout_seconds is not None:
            result['timeoutSeconds'] = self.timeout_seconds
        if self.max_prompt_token_count is not None:
            result['maxPromptTokenCount'] = self.max_prompt_token_count
        if self.max_completion_token_count is not None:
            result['maxCompletionTokenCount'] = self.max_completion_token_count
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateEvaluationLLMApiRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')
        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')
        if m.get('apiKey') is not None:
            self.api_key = m.get('apiKey')
        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')
        if m.get('timeoutSeconds') is not None:
            self.timeout_seconds = m.get('timeoutSeconds')
        if m.get('maxPromptTokenCount') is not None:
            self.max_prompt_token_count = m.get('maxPromptTokenCount')
        if m.get('maxCompletionTokenCount') is not None:
            self.max_completion_token_count = m.get('maxCompletionTokenCount')
        return self
