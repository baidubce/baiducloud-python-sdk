"""
Response model for DescribeEvaluatorResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.eval_judgement import EvalJudgement


class DescribeEvaluatorResponse(BceResponse):
    """
    DescribeEvaluatorResponse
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
        tags=None,
        method=None,
        granules=None,
        judgement=None,
    ):
        """
        Initialize DescribeEvaluatorResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param id: 评估器 ID。
        :type id: str (optional)

        :param name: 评估器名称。
        :type name: str (optional)

        :param description: 评估器描述。
        :type description: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param source: 来源。BUILTIN 表示预置，CUSTOM 表示自定义。
        :type source: str (optional)

        :param tags: 评估器标签。
        :type tags: List[str] (optional)

        :param method: method field
        :type method: str (optional)

        :param granules: 评估器支持粒度，可选项为 TRACE - 单轮对话 SESSION - 多轮会话。
        :type granules: List[str] (optional)

        :param judgement: judgement field
        :type judgement: EvalJudgement (optional)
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
        self.tags = tags
        self.method = method
        self.granules = granules
        self.judgement = judgement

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
        if self.tags is not None:
            result['tags'] = self.tags
        if self.method is not None:
            result['method'] = self.method
        if self.granules is not None:
            result['granules'] = self.granules
        if self.judgement is not None:
            result['judgement'] = self.judgement.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeEvaluatorResponse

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
        if m.get('tags') is not None:
            self.tags = m.get('tags')
        if m.get('method') is not None:
            self.method = m.get('method')
        if m.get('granules') is not None:
            self.granules = m.get('granules')
        if m.get('judgement') is not None:
            self.judgement = EvalJudgement().from_dict(m.get('judgement'))
        return self
