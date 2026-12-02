"""
PatternResult information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.bucket import Bucket

from baiducloud_python_sdk_bls.models.var_summary import VarSummary


class PatternResult(AbstractModel):
    """
    PatternResult
    """

    def __init__(
        self,
        model_id=None,
        label_concat=None,
        pattern_id=None,
        pattern=None,
        pattern_regexp=None,
        data_sample=None,
        event_num=None,
        earliest_ts=None,
        latest_ts=None,
        hist=None,
        var_summary=None,
    ):
        """
        Initialize PatternResult instance.

        :param model_id: 本次聚类任务的模型 ID
        :type model_id: str (optional)

        :param label_concat: 分组聚类时的分组取值；未设置 `aggFields` 时为空串
        :type label_concat: str (optional)

        :param pattern_id: 模式 ID，同一 `model_id` 与 `label_concat` 下唯一
        :type pattern_id: str (optional)

        :param pattern: 聚类模式（模板），变量位为 `<*>` 或 `<NUM>`、`<IP>` 等掩码占位符
        :type pattern: str (optional)

        :param pattern_regexp: 反查原始日志用的正则，可用于获取日志聚类样例日志
        :type pattern_regexp: str (optional)

        :param data_sample: 该模式下的一条原始日志样例
        :type data_sample: str (optional)

        :param event_num: 该模式下的日志条数
        :type event_num: int (optional)

        :param earliest_ts: 该模式下最早日志时间（毫秒时间戳）
        :type earliest_ts: int (optional)

        :param latest_ts: 该模式下最晚日志时间（毫秒时间戳）
        :type latest_ts: int (optional)

        :param hist: 时间直方图，按 `key` 从小到大排列；`enableHist=false` 时不返回
        :type hist: List[Bucket] (optional)

        :param var_summary: var_summary attribute
        :type var_summary: VarSummary (optional)
        """
        super().__init__()
        self.model_id = model_id
        self.label_concat = label_concat
        self.pattern_id = pattern_id
        self.pattern = pattern
        self.pattern_regexp = pattern_regexp
        self.data_sample = data_sample
        self.event_num = event_num
        self.earliest_ts = earliest_ts
        self.latest_ts = latest_ts
        self.hist = hist
        self.var_summary = var_summary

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
        if self.model_id is not None:
            result['model_id'] = self.model_id
        if self.label_concat is not None:
            result['label_concat'] = self.label_concat
        if self.pattern_id is not None:
            result['pattern_id'] = self.pattern_id
        if self.pattern is not None:
            result['pattern'] = self.pattern
        if self.pattern_regexp is not None:
            result['pattern_regexp'] = self.pattern_regexp
        if self.data_sample is not None:
            result['data_sample'] = self.data_sample
        if self.event_num is not None:
            result['event_num'] = self.event_num
        if self.earliest_ts is not None:
            result['earliest_ts'] = self.earliest_ts
        if self.latest_ts is not None:
            result['latest_ts'] = self.latest_ts
        if self.hist is not None:
            result['hist'] = [i.to_dict() for i in self.hist]
        if self.var_summary is not None:
            result['var_summary'] = self.var_summary.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PatternResult

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('model_id') is not None:
            self.model_id = m.get('model_id')
        if m.get('label_concat') is not None:
            self.label_concat = m.get('label_concat')
        if m.get('pattern_id') is not None:
            self.pattern_id = m.get('pattern_id')
        if m.get('pattern') is not None:
            self.pattern = m.get('pattern')
        if m.get('pattern_regexp') is not None:
            self.pattern_regexp = m.get('pattern_regexp')
        if m.get('data_sample') is not None:
            self.data_sample = m.get('data_sample')
        if m.get('event_num') is not None:
            self.event_num = m.get('event_num')
        if m.get('earliest_ts') is not None:
            self.earliest_ts = m.get('earliest_ts')
        if m.get('latest_ts') is not None:
            self.latest_ts = m.get('latest_ts')
        if m.get('hist') is not None:
            self.hist = [Bucket().from_dict(i) for i in m.get('hist')]
        if m.get('var_summary') is not None:
            self.var_summary = VarSummary().from_dict(m.get('var_summary'))
        return self
