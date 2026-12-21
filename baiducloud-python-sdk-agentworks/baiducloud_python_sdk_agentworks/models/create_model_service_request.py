"""
Request entity for CreateModelServiceRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateModelServiceRequest(AbstractModel):
    """
    Request entity for CreateModelServiceRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, source, model_name, base_url, api_key, context_window, max_output, downstream_model_id=None):
        """
        Initialize CreateModelServiceRequest request entity.

        :param source: 仅支持 CUSTOM_ENDPOINT；其他取值返回 400。
        :type source: str (required)

        :param model_name: 模型名称，1~40 字符，账号内唯一，且不得与星点模型重名。创建后不可修改。
        :type model_name: str (required)

        :param downstream_model_id: 运行期发给下游的 model 参数，不超过 128 字符；为空时运行期取 modelName。
        :type downstream_model_id: str (optional)

        :param base_url: 模型服务地址，必须为 https 公网地址，不超过 512 字符。拒绝回环、私网、链路本地等非公网地址。
        :type base_url: str (required)

        :param api_key: 模型服务凭据，不超过 512 字节，加密存储，响应和列表均不回显。
        :type api_key: str (required)

        :param context_window: 上下文窗口 token 数，必须为正整数。
        :type context_window: int (required)

        :param max_output: 单次回复最大输出 token 数，必须为正整数且不超过 contextWindow。
        :type max_output: int (required)
        """
        super().__init__()
        self.source = source
        self.model_name = model_name
        self.downstream_model_id = downstream_model_id
        self.base_url = base_url
        self.api_key = api_key
        self.context_window = context_window
        self.max_output = max_output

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
        if self.source is not None:
            result['source'] = self.source
        if self.model_name is not None:
            result['modelName'] = self.model_name
        if self.downstream_model_id is not None:
            result['downstreamModelId'] = self.downstream_model_id
        if self.base_url is not None:
            result['baseURL'] = self.base_url
        if self.api_key is not None:
            result['apiKey'] = self.api_key
        if self.context_window is not None:
            result['contextWindow'] = self.context_window
        if self.max_output is not None:
            result['maxOutput'] = self.max_output
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateModelServiceRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')
        if m.get('downstreamModelId') is not None:
            self.downstream_model_id = m.get('downstreamModelId')
        if m.get('baseURL') is not None:
            self.base_url = m.get('baseURL')
        if m.get('apiKey') is not None:
            self.api_key = m.get('apiKey')
        if m.get('contextWindow') is not None:
            self.context_window = m.get('contextWindow')
        if m.get('maxOutput') is not None:
            self.max_output = m.get('maxOutput')
        return self
