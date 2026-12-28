"""
EvalJudgementRequest information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.eval_code import EvalCode

from baiducloud_python_sdk_apm.models.eval_score_field import EvalScoreField


class EvalJudgementRequest(AbstractModel):
    """
    EvalJudgementRequest
    """

    def __init__(self, prompt=None, skill_ids=None, code=None, score=None):
        """
        Initialize EvalJudgementRequest instance.

        :param prompt: prompt attribute
        :type prompt: str (optional)

        :param skill_ids: 挂载的skill ID列表，选填，最多16个，每个ID必须存在。CODE_AS_A_JUDGE 时忽略并清空。
        :type skill_ids: List[str] (optional)

        :param code: code attribute
        :type code: EvalCode (optional)

        :param score: score attribute
        :type score: EvalScoreField (optional)
        """
        super().__init__()
        self.prompt = prompt
        self.skill_ids = skill_ids
        self.code = code
        self.score = score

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
        if self.prompt is not None:
            result['prompt'] = self.prompt
        if self.skill_ids is not None:
            result['skillIds'] = self.skill_ids
        if self.code is not None:
            result['code'] = self.code.to_dict()
        if self.score is not None:
            result['score'] = self.score.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalJudgementRequest

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')
        if m.get('skillIds') is not None:
            self.skill_ids = m.get('skillIds')
        if m.get('code') is not None:
            self.code = EvalCode().from_dict(m.get('code'))
        if m.get('score') is not None:
            self.score = EvalScoreField().from_dict(m.get('score'))
        return self
