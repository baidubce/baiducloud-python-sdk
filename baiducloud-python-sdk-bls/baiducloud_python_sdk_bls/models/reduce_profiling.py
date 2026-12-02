"""
ReduceProfiling information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.profiling_section import ProfilingSection


class ReduceProfiling(AbstractModel):
    """
    ReduceProfiling
    """

    def __init__(
        self,
        taken_millis=None,
        fetch_millis=None,
        reduce_millis=None,
        train_rows=None,
        analyzed_rows=None,
        matched_rows=None,
        matched_ratio=None,
        cluster_count=None,
        pattern_count=None,
        truncated=None,
        sim_th=None,
        hist_interval_millis=None,
        sections=None,
    ):
        """
        Initialize ReduceProfiling instance.

        :param taken_millis: 任务总耗时（毫秒），与顶层 `taken` 同源
        :type taken_millis: int (optional)

        :param fetch_millis: 取数（采样查询）耗时（毫秒）
        :type fetch_millis: int (optional)

        :param reduce_millis: 聚类（训练、匹配、聚合）耗时（毫秒）
        :type reduce_millis: int (optional)

        :param train_rows: 参与训练的行数
        :type train_rows: int (optional)

        :param analyzed_rows: 参与匹配的行数
        :type analyzed_rows: int (optional)

        :param matched_rows: 成功匹配到模板的行数
        :type matched_rows: int (optional)

        :param matched_ratio: 聚类覆盖率，即 `matchedRows / analyzedRows`，范围 0 到 1
        :type matched_ratio: float (optional)

        :param cluster_count: cluster_count attribute
        :type cluster_count: int (optional)

        :param pattern_count: 实际返回的 pattern 数
        :type pattern_count: int (optional)

        :param truncated: 是否因 `maxPatterns` 截断过
        :type truncated: bool (optional)

        :param sim_th: 本次实际生效的相似度阈值
        :type sim_th: float (optional)

        :param hist_interval_millis: 时间直方图的实际分桶粒度（毫秒）
        :type hist_interval_millis: int (optional)

        :param sections: 聚类内部各阶段耗时明细，按总耗时降序排列
        :type sections: List[ProfilingSection] (optional)
        """
        super().__init__()
        self.taken_millis = taken_millis
        self.fetch_millis = fetch_millis
        self.reduce_millis = reduce_millis
        self.train_rows = train_rows
        self.analyzed_rows = analyzed_rows
        self.matched_rows = matched_rows
        self.matched_ratio = matched_ratio
        self.cluster_count = cluster_count
        self.pattern_count = pattern_count
        self.truncated = truncated
        self.sim_th = sim_th
        self.hist_interval_millis = hist_interval_millis
        self.sections = sections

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
        if self.taken_millis is not None:
            result['takenMillis'] = self.taken_millis
        if self.fetch_millis is not None:
            result['fetchMillis'] = self.fetch_millis
        if self.reduce_millis is not None:
            result['reduceMillis'] = self.reduce_millis
        if self.train_rows is not None:
            result['trainRows'] = self.train_rows
        if self.analyzed_rows is not None:
            result['analyzedRows'] = self.analyzed_rows
        if self.matched_rows is not None:
            result['matchedRows'] = self.matched_rows
        if self.matched_ratio is not None:
            result['matchedRatio'] = self.matched_ratio
        if self.cluster_count is not None:
            result['clusterCount'] = self.cluster_count
        if self.pattern_count is not None:
            result['patternCount'] = self.pattern_count
        if self.truncated is not None:
            result['truncated'] = self.truncated
        if self.sim_th is not None:
            result['simTh'] = self.sim_th
        if self.hist_interval_millis is not None:
            result['histIntervalMillis'] = self.hist_interval_millis
        if self.sections is not None:
            result['sections'] = [i.to_dict() for i in self.sections]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ReduceProfiling

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('takenMillis') is not None:
            self.taken_millis = m.get('takenMillis')
        if m.get('fetchMillis') is not None:
            self.fetch_millis = m.get('fetchMillis')
        if m.get('reduceMillis') is not None:
            self.reduce_millis = m.get('reduceMillis')
        if m.get('trainRows') is not None:
            self.train_rows = m.get('trainRows')
        if m.get('analyzedRows') is not None:
            self.analyzed_rows = m.get('analyzedRows')
        if m.get('matchedRows') is not None:
            self.matched_rows = m.get('matchedRows')
        if m.get('matchedRatio') is not None:
            self.matched_ratio = m.get('matchedRatio')
        if m.get('clusterCount') is not None:
            self.cluster_count = m.get('clusterCount')
        if m.get('patternCount') is not None:
            self.pattern_count = m.get('patternCount')
        if m.get('truncated') is not None:
            self.truncated = m.get('truncated')
        if m.get('simTh') is not None:
            self.sim_th = m.get('simTh')
        if m.get('histIntervalMillis') is not None:
            self.hist_interval_millis = m.get('histIntervalMillis')
        if m.get('sections') is not None:
            self.sections = [ProfilingSection().from_dict(i) for i in m.get('sections')]
        return self
