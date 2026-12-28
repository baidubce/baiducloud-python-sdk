"""
Request entity for ExportCompareExperimentResultsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.experiment_score_range import ExperimentScoreRange
from baiducloud_python_sdk_apm.models.experiment_score_delta import ExperimentScoreDelta
from baiducloud_python_sdk_apm.models.filter import Filter


class ExportCompareExperimentResultsRequest(AbstractModel):
    """
    Request entity for ExportCompareExperimentResultsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        base_experiment_run_id,
        compare_expriment_run_ids,
        export_format,
        dataset_record_id=None,
        state=None,
        evaluation_state=None,
        evaluation_results=None,
        evaluation_results_delta=None,
        dataset_records=None,
        export_contents=None,
    ):
        """
        Initialize ExportCompareExperimentResultsRequest request entity.

        :param base_experiment_run_id: 基准实验记录 ID。
        :type base_experiment_run_id: str (required)

        :param compare_expriment_run_ids: 对比实验记录 ID 列表，传入 1 到 4 个。各 ID 互不重复，且不能与基准实验相同。
        :type compare_expriment_run_ids: List[str] (required)

        :param dataset_record_id: 数据集记录 ID，精确匹配。
        :type dataset_record_id: str (optional)

        :param state: 基准实验执行状态，SUCCESS / FAILED。
        :type state: str (optional)

        :param evaluation_state: 基准实验评估状态，SUCCESS / FAILED。
        :type evaluation_state: str (optional)

        :param evaluation_results: 基准实验评估得分筛选。多个条件需同时满足。
        :type evaluation_results: List[ExperimentScoreRange] (optional)

        :param evaluation_results_delta: 数值型归一化分差筛选。至少一个对比实验同时满足全部分差条件，整条对比结果才命中。
        :type evaluation_results_delta: List[ExperimentScoreDelta] (optional)

        :param dataset_records: 按基准实验的数据集字段筛选。多个条件需同时满足。
        :type dataset_records: List[Filter] (optional)

        :param export_format: 下载文件格式。支持 CSV 和 JSONL，区分大小写。
        :type export_format: str (required)

        :param export_contents: export_contents parameter
        :type export_contents: List[str] (optional)
        """
        super().__init__()
        self.base_experiment_run_id = base_experiment_run_id
        self.compare_expriment_run_ids = compare_expriment_run_ids
        self.dataset_record_id = dataset_record_id
        self.state = state
        self.evaluation_state = evaluation_state
        self.evaluation_results = evaluation_results
        self.evaluation_results_delta = evaluation_results_delta
        self.dataset_records = dataset_records
        self.export_format = export_format
        self.export_contents = export_contents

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
        if self.base_experiment_run_id is not None:
            result['baseExperimentRunId'] = self.base_experiment_run_id
        if self.compare_expriment_run_ids is not None:
            result['compareExprimentRunIds'] = self.compare_expriment_run_ids
        if self.dataset_record_id is not None:
            result['datasetRecordId'] = self.dataset_record_id
        if self.state is not None:
            result['state'] = self.state
        if self.evaluation_state is not None:
            result['evaluationState'] = self.evaluation_state
        if self.evaluation_results is not None:
            result['evaluationResults'] = [i.to_dict() for i in self.evaluation_results]
        if self.evaluation_results_delta is not None:
            result['evaluationResultsDelta'] = [i.to_dict() for i in self.evaluation_results_delta]
        if self.dataset_records is not None:
            result['datasetRecords'] = [i.to_dict() for i in self.dataset_records]
        if self.export_format is not None:
            result['exportFormat'] = self.export_format
        if self.export_contents is not None:
            result['exportContents'] = self.export_contents
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExportCompareExperimentResultsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('baseExperimentRunId') is not None:
            self.base_experiment_run_id = m.get('baseExperimentRunId')
        if m.get('compareExprimentRunIds') is not None:
            self.compare_expriment_run_ids = m.get('compareExprimentRunIds')
        if m.get('datasetRecordId') is not None:
            self.dataset_record_id = m.get('datasetRecordId')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('evaluationState') is not None:
            self.evaluation_state = m.get('evaluationState')
        if m.get('evaluationResults') is not None:
            self.evaluation_results = [ExperimentScoreRange().from_dict(i) for i in m.get('evaluationResults')]
        if m.get('evaluationResultsDelta') is not None:
            self.evaluation_results_delta = [
                ExperimentScoreDelta().from_dict(i) for i in m.get('evaluationResultsDelta')
            ]
        if m.get('datasetRecords') is not None:
            self.dataset_records = [Filter().from_dict(i) for i in m.get('datasetRecords')]
        if m.get('exportFormat') is not None:
            self.export_format = m.get('exportFormat')
        if m.get('exportContents') is not None:
            self.export_contents = m.get('exportContents')
        return self
