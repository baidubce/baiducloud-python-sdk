"""
Response model for DescribeEvaluationLLMApiResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DescribeEvaluationLLMApiResponse(BceResponse):
    """
    DescribeEvaluationLLMApiResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        id=None,
        name=None,
        description=None,
        created_timestamp=None,
        updated_timestamp=None,
        source=None,
        protocol=None,
        endpoint=None,
        api_key=None,
        model_name=None,
        timeout_seconds=None,
        max_prompt_token_count=None,
        max_completion_token_count=None,
    ):
        """
        Initialize DescribeEvaluationLLMApiResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param id: 评估模型服务 ID。
        :type id: str (optional)

        :param name: API名称。
        :type name: str (optional)

        :param description: API描述。
        :type description: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param source: LLM API来源，可选项为 BUILTIN - 系统预置 CUSTOM - 用户自定义。
        :type source: str (optional)

        :param protocol: 协议，可选项为 OPEN_AI - OpenAI兼容协议。
        :type protocol: str (optional)

        :param endpoint: API endpoint，source=CUSTOM时返回，source=BUILTIN时不返回。
        :type endpoint: str (optional)

        :param api_key: 自定义模型服务的访问凭据，请妥善保管，预置服务省略。
        :type api_key: str (optional)

        :param model_name: 模型名称。
        :type model_name: str (optional)

        :param timeout_seconds: 调用超时阈值，单位为秒。
        :type timeout_seconds: float (optional)

        :param max_prompt_token_count: 最大输入token数。
        :type max_prompt_token_count: int (optional)

        :param max_completion_token_count: 最大输出token数。
        :type max_completion_token_count: int (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.id = id
        self.name = name
        self.description = description
        self.created_timestamp = created_timestamp
        self.updated_timestamp = updated_timestamp
        self.source = source
        self.protocol = protocol
        self.endpoint = endpoint
        self.api_key = api_key
        self.model_name = model_name
        self.timeout_seconds = timeout_seconds
        self.max_prompt_token_count = max_prompt_token_count
        self.max_completion_token_count = max_completion_token_count

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.success is not None:
            result['success'] = self.success
        if self.code is not None:
            result['code'] = self.code
        if self.message is not None:
            result['message'] = self.message
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.source is not None:
            result['source'] = self.source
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
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeEvaluationLLMApiResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        if m.get('source') is not None:
            self.source = m.get('source')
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
