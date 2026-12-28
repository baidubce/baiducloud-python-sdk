"""
Request entity for CompareExperimentResultsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.experiment_score_range import ExperimentScoreRange
from baiducloud_python_sdk_apm.models.experiment_score_delta import ExperimentScoreDelta
from baiducloud_python_sdk_apm.models.filter import Filter


class CompareExperimentResultsRequest(AbstractModel):
    """
    Request entity for CompareExperimentResultsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        base_experiment_run_id,
        compare_expriment_run_ids,
        page_no,
        page_size,
        state=None,
        evaluation_state=None,
        evaluation_results=None,
        evaluation_results_delta=None,
        dataset_records=None,
        dataset_record_id=None,
    ):
        """
        Initialize CompareExperimentResultsRequest request entity.

        :param base_experiment_run_id: 基础实验记录ID。
        :type base_experiment_run_id: str (required)

        :param compare_expriment_run_ids: 对比实验记录 ID 列表，传入 1 到 4 个。各 ID 互不重复，且不能与基准实验相同。
        :type compare_expriment_run_ids: List[str] (required)

        :param state: 按实验状态筛选，可选项为 SUCCESS - 成功 FAILED - 失败。
        :type state: str (optional)

        :param evaluation_state: 按评估状态筛选，可选项为 SUCCESS - 成功 FAILED - 失败。
        :type evaluation_state: str (optional)

        :param evaluation_results: 按评估结果筛选。
        :type evaluation_results: List[ExperimentScoreRange] (optional)

        :param evaluation_results_delta: 按基准分差进行筛选。
        :type evaluation_results_delta: List[ExperimentScoreDelta] (optional)

        :param dataset_records: 按数据集筛选。
        :type dataset_records: List[Filter] (optional)

        :param page_no: 页码，从1开始计数。
        :type page_no: int (required)

        :param page_size: 每页数量，取值[1, 100]。
        :type page_size: int (required)

        :param dataset_record_id: 数据集记录 ID，精确匹配。
        :type dataset_record_id: str (optional)
        """
        super().__init__()
        self.base_experiment_run_id = base_experiment_run_id
        self.compare_expriment_run_ids = compare_expriment_run_ids
        self.state = state
        self.evaluation_state = evaluation_state
        self.evaluation_results = evaluation_results
        self.evaluation_results_delta = evaluation_results_delta
        self.dataset_records = dataset_records
        self.page_no = page_no
        self.page_size = page_size
        self.dataset_record_id = dataset_record_id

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
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.dataset_record_id is not None:
            result['datasetRecordId'] = self.dataset_record_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CompareExperimentResultsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('baseExperimentRunId') is not None:
            self.base_experiment_run_id = m.get('baseExperimentRunId')
        if m.get('compareExprimentRunIds') is not None:
            self.compare_expriment_run_ids = m.get('compareExprimentRunIds')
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
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('datasetRecordId') is not None:
            self.dataset_record_id = m.get('datasetRecordId')
        return self
