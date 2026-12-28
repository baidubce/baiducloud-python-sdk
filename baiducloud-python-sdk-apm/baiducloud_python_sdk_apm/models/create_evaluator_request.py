"""
Request entity for CreateEvaluatorRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.eval_judgement_request import EvalJudgementRequest


class CreateEvaluatorRequest(AbstractModel):
    """
    Request entity for CreateEvaluatorRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, method, granules, judgement, description=None, tags=None):
        """
        Initialize CreateEvaluatorRequest request entity.

        :param name: 评估器名称，最多128个字符，不能包含控制字符，首尾不能有空格。
        :type name: str (required)

        :param description: 评估器描述。
        :type description: str (optional)

        :param tags: 评估器标签（评估方向），最多16个，单个最多64个字符，重复项自动去重。
        :type tags: List[str] (optional)

        :param method: method parameter
        :type method: str (required)

        :param granules: 评估器支持粒度，至少一个，可多选为 TRACE - 单轮对话 SESSION - 多轮会话。
        :type granules: List[str] (required)

        :param judgement: judgement parameter
        :type judgement: EvalJudgementRequest (required)
        """
        super().__init__()
        self.name = name
        self.description = description
        self.tags = tags
        self.method = method
        self.granules = granules
        self.judgement = judgement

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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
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
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateEvaluatorRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('tags') is not None:
            self.tags = m.get('tags')
        if m.get('method') is not None:
            self.method = m.get('method')
        if m.get('granules') is not None:
            self.granules = m.get('granules')
        if m.get('judgement') is not None:
            self.judgement = EvalJudgementRequest().from_dict(m.get('judgement'))
        return self
