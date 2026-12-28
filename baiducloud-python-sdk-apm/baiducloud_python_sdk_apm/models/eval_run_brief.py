"""
EvalRunBrief information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.eval_llm_api_brief import EvalLLMApiBrief


class EvalRunBrief(AbstractModel):
    """
    EvalRunBrief
    """

    def __init__(
        self,
        id=None,
        name=None,
        mode=None,
        state=None,
        llm_api_id=None,
        llm_api=None,
        created_timestamp=None,
        begin_timestamp=None,
    ):
        """
        Initialize EvalRunBrief instance.

        :param id: 当前运行的评估任务 ID。
        :type id: str (optional)

        :param name: 当前运行的评估任务名称。
        :type name: str (optional)

        :param mode: CONTINUOUS / BACKFILL。
        :type mode: str (optional)

        :param state: 仅返回RUNNING任务。
        :type state: str (optional)

        :param llm_api_id: 任务选择的判定模型。
        :type llm_api_id: str (optional)

        :param llm_api: llm_api attribute
        :type llm_api: EvalLLMApiBrief (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param begin_timestamp: 启动时间，UTC。
        :type begin_timestamp: str (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.mode = mode
        self.state = state
        self.llm_api_id = llm_api_id
        self.llm_api = llm_api
        self.created_timestamp = created_timestamp
        self.begin_timestamp = begin_timestamp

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
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.mode is not None:
            result['mode'] = self.mode
        if self.state is not None:
            result['state'] = self.state
        if self.llm_api_id is not None:
            result['llmApiId'] = self.llm_api_id
        if self.llm_api is not None:
            result['llmApi'] = self.llm_api.to_dict()
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalRunBrief

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('llmApiId') is not None:
            self.llm_api_id = m.get('llmApiId')
        if m.get('llmApi') is not None:
            self.llm_api = EvalLLMApiBrief().from_dict(m.get('llmApi'))
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        return self
