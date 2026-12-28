"""
EvaluationStrategy information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_apm.models.eval_run_brief import EvalRunBrief

from baiducloud_python_sdk_apm.models.eval_datasource import EvalDatasource

from baiducloud_python_sdk_apm.models.eval_evaluator_binding import EvalEvaluatorBinding


class EvaluationStrategy(AbstractModel):
    """
    EvaluationStrategy
    """

    def __init__(
        self,
        id=None,
        name=None,
        description=None,
        created_timestamp=None,
        updated_timestamp=None,
        running_run_count=None,
        running_runs=None,
        datasource=None,
        evaluators=None,
    ):
        """
        Initialize EvaluationStrategy instance.

        :param id: 评估策略 ID。
        :type id: str (optional)

        :param name: 评估策略名称。
        :type name: str (optional)

        :param description: 策略描述。
        :type description: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param running_run_count: 等于runningRuns长度，只统计RUNNING任务。
        :type running_run_count: int (optional)

        :param running_runs: 与当前策略绑定的正在运行任务。无任务时返回[]。
        :type running_runs: List[EvalRunBrief] (optional)

        :param datasource: datasource attribute
        :type datasource: EvalDatasource (optional)

        :param evaluators: 绑定的评估器。
        :type evaluators: List[EvalEvaluatorBinding] (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.description = description
        self.created_timestamp = created_timestamp
        self.updated_timestamp = updated_timestamp
        self.running_run_count = running_run_count
        self.running_runs = running_runs
        self.datasource = datasource
        self.evaluators = evaluators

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
        if self.description is not None:
            result['description'] = self.description
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.running_run_count is not None:
            result['runningRunCount'] = self.running_run_count
        if self.running_runs is not None:
            result['runningRuns'] = [i.to_dict() for i in self.running_runs]
        if self.datasource is not None:
            result['datasource'] = self.datasource.to_dict()
        if self.evaluators is not None:
            result['evaluators'] = [i.to_dict() for i in self.evaluators]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvaluationStrategy

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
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
        if m.get('runningRunCount') is not None:
            self.running_run_count = m.get('runningRunCount')
        if m.get('runningRuns') is not None:
            self.running_runs = [EvalRunBrief().from_dict(i) for i in m.get('runningRuns')]
        if m.get('datasource') is not None:
            self.datasource = EvalDatasource().from_dict(m.get('datasource'))
        if m.get('evaluators') is not None:
            self.evaluators = [EvalEvaluatorBinding().from_dict(i) for i in m.get('evaluators')]
        return self
