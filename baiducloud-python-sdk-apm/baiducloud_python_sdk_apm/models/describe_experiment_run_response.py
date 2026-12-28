"""
Response model for DescribeExperimentRunResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.experiment_run_strategy import ExperimentRunStrategy
from baiducloud_python_sdk_apm.models.experiment_run_dataset import ExperimentRunDataset
from baiducloud_python_sdk_apm.models.experiment_run_target import ExperimentRunTarget
from baiducloud_python_sdk_apm.models.experiment_evaluator_score import ExperimentEvaluatorScore


class DescribeExperimentRunResponse(BceResponse):
    """
    DescribeExperimentRunResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        id=None,
        name=None,
        created_timestamp=None,
        updated_timestamp=None,
        completed_timestamp=None,
        state=None,
        reason=None,
        experiment_strategy=None,
        dataset=None,
        execute_type=None,
        target=None,
        success_result_count=None,
        failed_result_count=None,
        total_token_count=None,
        evaluation_normalized_score=None,
        evaluation_results=None,
    ):
        """
        Initialize DescribeExperimentRunResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param id: 实验记录 ID。
        :type id: str (optional)

        :param name: 实验记录。
        :type name: str (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)

        :param updated_timestamp: 最近更新时间，使用 UTC 时间。
        :type updated_timestamp: str (optional)

        :param completed_timestamp: 结束时间，UTC时间。
        :type completed_timestamp: str (optional)

        :param state: state field
        :type state: str (optional)

        :param reason: 处于当前状态的原因。
        :type reason: str (optional)

        :param experiment_strategy: experiment_strategy field
        :type experiment_strategy: ExperimentRunStrategy (optional)

        :param dataset: dataset field
        :type dataset: ExperimentRunDataset (optional)

        :param execute_type: 执行方式，可选项为 PLATFORM - 平台执行 LOCAL - 本地执行。
        :type execute_type: str (optional)

        :param target: target field
        :type target: ExperimentRunTarget (optional)

        :param success_result_count: 执行结果统计信息 成功执行结果数。
        :type success_result_count: int (optional)

        :param failed_result_count: 失败执行结果数。
        :type failed_result_count: int (optional)

        :param total_token_count: 总token数。
        :type total_token_count: int (optional)

        :param evaluation_normalized_score: 总归一化得分，只统计成功的 NUMBER 评估结果 总归一化得分。
        :type evaluation_normalized_score: float (optional)

        :param evaluation_results: evaluation_results field
        :type evaluation_results: List[ExperimentEvaluatorScore] (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.id = id
        self.name = name
        self.created_timestamp = created_timestamp
        self.updated_timestamp = updated_timestamp
        self.completed_timestamp = completed_timestamp
        self.state = state
        self.reason = reason
        self.experiment_strategy = experiment_strategy
        self.dataset = dataset
        self.execute_type = execute_type
        self.target = target
        self.success_result_count = success_result_count
        self.failed_result_count = failed_result_count
        self.total_token_count = total_token_count
        self.evaluation_normalized_score = evaluation_normalized_score
        self.evaluation_results = evaluation_results

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.success is not None:
            result['success'] = self.success
        if self.code is not None:
            result['code'] = self.code
        if self.message is not None:
            result['message'] = self.message
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        if self.updated_timestamp is not None:
            result['updatedTimestamp'] = self.updated_timestamp
        if self.completed_timestamp is not None:
            result['completedTimestamp'] = self.completed_timestamp
        if self.state is not None:
            result['state'] = self.state
        if self.reason is not None:
            result['reason'] = self.reason
        if self.experiment_strategy is not None:
            result['experimentStrategy'] = self.experiment_strategy.to_dict()
        if self.dataset is not None:
            result['dataset'] = self.dataset.to_dict()
        if self.execute_type is not None:
            result['executeType'] = self.execute_type
        if self.target is not None:
            result['target'] = self.target.to_dict()
        if self.success_result_count is not None:
            result['successResultCount'] = self.success_result_count
        if self.failed_result_count is not None:
            result['failedResultCount'] = self.failed_result_count
        if self.total_token_count is not None:
            result['totalTokenCount'] = self.total_token_count
        if self.evaluation_normalized_score is not None:
            result['evaluationNormalizedScore'] = self.evaluation_normalized_score
        if self.evaluation_results is not None:
            result['evaluationResults'] = [i.to_dict() for i in self.evaluation_results]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeExperimentRunResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        if m.get('updatedTimestamp') is not None:
            self.updated_timestamp = m.get('updatedTimestamp')
        if m.get('completedTimestamp') is not None:
            self.completed_timestamp = m.get('completedTimestamp')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        if m.get('experimentStrategy') is not None:
            self.experiment_strategy = ExperimentRunStrategy().from_dict(m.get('experimentStrategy'))
        if m.get('dataset') is not None:
            self.dataset = ExperimentRunDataset().from_dict(m.get('dataset'))
        if m.get('executeType') is not None:
            self.execute_type = m.get('executeType')
        if m.get('target') is not None:
            self.target = ExperimentRunTarget().from_dict(m.get('target'))
        if m.get('successResultCount') is not None:
            self.success_result_count = m.get('successResultCount')
        if m.get('failedResultCount') is not None:
            self.failed_result_count = m.get('failedResultCount')
        if m.get('totalTokenCount') is not None:
            self.total_token_count = m.get('totalTokenCount')
        if m.get('evaluationNormalizedScore') is not None:
            self.evaluation_normalized_score = m.get('evaluationNormalizedScore')
        if m.get('evaluationResults') is not None:
            self.evaluation_results = [ExperimentEvaluatorScore().from_dict(i) for i in m.get('evaluationResults')]
        return self
