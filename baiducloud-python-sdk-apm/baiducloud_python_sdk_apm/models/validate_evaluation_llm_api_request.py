"""
Request entity for ValidateEvaluationLLMApiRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ValidateEvaluationLLMApiRequest(AbstractModel):
    """
    Request entity for ValidateEvaluationLLMApiRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, protocol, endpoint, api_key, model_name, timeout_seconds=None):
        """
        Initialize ValidateEvaluationLLMApiRequest request entity.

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
        """
        super().__init__()
        self.protocol = protocol
        self.endpoint = endpoint
        self.api_key = api_key
        self.model_name = model_name
        self.timeout_seconds = timeout_seconds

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ValidateEvaluationLLMApiRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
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
        return self
