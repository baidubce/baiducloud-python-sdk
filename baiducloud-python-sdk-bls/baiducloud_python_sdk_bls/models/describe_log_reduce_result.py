"""
DescribeLogReduceResult information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.log_pattern_task import LogPatternTask

from baiducloud_python_sdk_bls.models.pattern_result import PatternResult

from baiducloud_python_sdk_bls.models.reduce_profiling import ReduceProfiling


class DescribeLogReduceResult(AbstractModel):
    """
    DescribeLogReduceResult
    """

    def __init__(
        self, status=None, taken=None, task=None, patterns=None, profiling=None, error_code=None, error_msg=None
    ):
        """
        Initialize DescribeLogReduceResult instance.

        :param status: 任务状态：`Running` / `Finished` / `Failed`
        :type status: str (optional)

        :param taken: 任务耗时（毫秒），任务运行中表示已运行时长
        :type taken: int (optional)

        :param task: task attribute
        :type task: LogPatternTask (optional)

        :param patterns: 聚类结果，按 `event_num` 降序排列；非 `Finished` 时为空数组
        :type patterns: List[PatternResult] (optional)

        :param profiling: profiling attribute
        :type profiling: ReduceProfiling (optional)

        :param error_code: 失败错误码，仅 `status=Failed` 时返回；结果过期时为 `SaveResultFailed`
        :type error_code: str (optional)

        :param error_msg: 失败原因，仅 `status=Failed` 或结果过期时返回
        :type error_msg: str (optional)
        """
        super().__init__()
        self.status = status
        self.taken = taken
        self.task = task
        self.patterns = patterns
        self.profiling = profiling
        self.error_code = error_code
        self.error_msg = error_msg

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
        if self.status is not None:
            result['status'] = self.status
        if self.taken is not None:
            result['taken'] = self.taken
        if self.task is not None:
            result['task'] = self.task.to_dict()
        if self.patterns is not None:
            result['patterns'] = [i.to_dict() for i in self.patterns]
        if self.profiling is not None:
            result['profiling'] = self.profiling.to_dict()
        if self.error_code is not None:
            result['errorCode'] = self.error_code
        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeLogReduceResult

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('taken') is not None:
            self.taken = m.get('taken')
        if m.get('task') is not None:
            self.task = LogPatternTask().from_dict(m.get('task'))
        if m.get('patterns') is not None:
            self.patterns = [PatternResult().from_dict(i) for i in m.get('patterns')]
        if m.get('profiling') is not None:
            self.profiling = ReduceProfiling().from_dict(m.get('profiling'))
        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')
        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')
        return self
