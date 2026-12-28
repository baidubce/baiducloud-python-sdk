"""
Request entity for DescribeExperimentResultsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.experiment_score_range import ExperimentScoreRange
from baiducloud_python_sdk_apm.models.filter import Filter


class DescribeExperimentResultsRequest(AbstractModel):
    """
    Request entity for DescribeExperimentResultsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        experiment_run_id,
        state=None,
        evaluation_state=None,
        evaluation_results=None,
        dataset_records=None,
        marker=None,
        dataset_record_id=None,
    ):
        """
        Initialize DescribeExperimentResultsRequest request entity.

        :param experiment_run_id: 实验记录ID。
        :type experiment_run_id: str (required)

        :param state: 按实验状态筛选，可选项为 SUCCESS - 成功 FAILED - 失败。
        :type state: str (optional)

        :param evaluation_state: 按评估状态筛选，可选项为 SUCCESS - 成功 FAILED - 失败。
        :type evaluation_state: str (optional)

        :param evaluation_results: 按评估结果筛选。
        :type evaluation_results: List[ExperimentScoreRange] (optional)

        :param dataset_records: 按数据集筛选。
        :type dataset_records: List[Filter] (optional)

        :param marker: 翻页游标，首次请求可省略，后续请求原样传入上一页的 nextMarker。
        :type marker: str (optional)

        :param dataset_record_id: 数据集记录 ID，精确匹配。
        :type dataset_record_id: str (optional)
        """
        super().__init__()
        self.experiment_run_id = experiment_run_id
        self.state = state
        self.evaluation_state = evaluation_state
        self.evaluation_results = evaluation_results
        self.dataset_records = dataset_records
        self.marker = marker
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
        if self.experiment_run_id is not None:
            result['experimentRunId'] = self.experiment_run_id
        if self.state is not None:
            result['state'] = self.state
        if self.evaluation_state is not None:
            result['evaluationState'] = self.evaluation_state
        if self.evaluation_results is not None:
            result['evaluationResults'] = [i.to_dict() for i in self.evaluation_results]
        if self.dataset_records is not None:
            result['datasetRecords'] = [i.to_dict() for i in self.dataset_records]
        if self.marker is not None:
            result['marker'] = self.marker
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
        :rtype: DescribeExperimentResultsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('experimentRunId') is not None:
            self.experiment_run_id = m.get('experimentRunId')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('evaluationState') is not None:
            self.evaluation_state = m.get('evaluationState')
        if m.get('evaluationResults') is not None:
            self.evaluation_results = [ExperimentScoreRange().from_dict(i) for i in m.get('evaluationResults')]
        if m.get('datasetRecords') is not None:
            self.dataset_records = [Filter().from_dict(i) for i in m.get('datasetRecords')]
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('datasetRecordId') is not None:
            self.dataset_record_id = m.get('datasetRecordId')
        return self
