"""
EvalResultExecutionDetail information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.eval_result_skill import EvalResultSkill


class EvalResultExecutionDetail(AbstractModel):
    """
    EvalResultExecutionDetail
    """

    def __init__(
        self,
        method=None,
        llm_api_id=None,
        model_name=None,
        skills=None,
        started_timestamp=None,
        finished_timestamp=None,
        duration_ms=None,
        input_token_count=None,
        output_token_count=None,
        total_token_count=None,
    ):
        """
        Initialize EvalResultExecutionDetail instance.

        :param method: method attribute
        :type method: str (optional)

        :param llm_api_id: 本次评估使用的LLM API ID。
        :type llm_api_id: str (optional)

        :param model_name: 模型名称，取自LLM API配置，LLM API已被删除时为空。
        :type model_name: str (optional)

        :param skills: 评估器当前挂载的skill列表，评估器已被删除时为空数组。
        :type skills: List[EvalResultSkill] (optional)

        :param started_timestamp: 评估开始/结束时间，单位为毫秒时间戳。
        :type started_timestamp: int (optional)

        :param finished_timestamp: 执行结束时间。
        :type finished_timestamp: int (optional)

        :param duration_ms: 判定用时，单位为毫秒，= finishedTimestamp - startedTimestamp。
        :type duration_ms: int (optional)

        :param input_token_count: token消耗 输入token数。
        :type input_token_count: int (optional)

        :param output_token_count: 输出token数。
        :type output_token_count: int (optional)

        :param total_token_count: token总数 = 输入 + 输出。
        :type total_token_count: int (optional)
        """
        super().__init__()
        self.method = method
        self.llm_api_id = llm_api_id
        self.model_name = model_name
        self.skills = skills
        self.started_timestamp = started_timestamp
        self.finished_timestamp = finished_timestamp
        self.duration_ms = duration_ms
        self.input_token_count = input_token_count
        self.output_token_count = output_token_count
        self.total_token_count = total_token_count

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
        if self.method is not None:
            result['method'] = self.method
        if self.llm_api_id is not None:
            result['llmApiId'] = self.llm_api_id
        if self.model_name is not None:
            result['modelName'] = self.model_name
        if self.skills is not None:
            result['skills'] = [i.to_dict() for i in self.skills]
        if self.started_timestamp is not None:
            result['startedTimestamp'] = self.started_timestamp
        if self.finished_timestamp is not None:
            result['finishedTimestamp'] = self.finished_timestamp
        if self.duration_ms is not None:
            result['durationMs'] = self.duration_ms
        if self.input_token_count is not None:
            result['inputTokenCount'] = self.input_token_count
        if self.output_token_count is not None:
            result['outputTokenCount'] = self.output_token_count
        if self.total_token_count is not None:
            result['totalTokenCount'] = self.total_token_count
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalResultExecutionDetail

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('method') is not None:
            self.method = m.get('method')
        if m.get('llmApiId') is not None:
            self.llm_api_id = m.get('llmApiId')
        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')
        if m.get('skills') is not None:
            self.skills = [EvalResultSkill().from_dict(i) for i in m.get('skills')]
        if m.get('startedTimestamp') is not None:
            self.started_timestamp = m.get('startedTimestamp')
        if m.get('finishedTimestamp') is not None:
            self.finished_timestamp = m.get('finishedTimestamp')
        if m.get('durationMs') is not None:
            self.duration_ms = m.get('durationMs')
        if m.get('inputTokenCount') is not None:
            self.input_token_count = m.get('inputTokenCount')
        if m.get('outputTokenCount') is not None:
            self.output_token_count = m.get('outputTokenCount')
        if m.get('totalTokenCount') is not None:
            self.total_token_count = m.get('totalTokenCount')
        return self
