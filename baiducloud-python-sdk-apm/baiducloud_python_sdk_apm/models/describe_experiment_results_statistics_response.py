"""
Response model for DescribeExperimentResultsStatisticsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.eval_score_distribution_item import EvalScoreDistributionItem


class DescribeExperimentResultsStatisticsResponse(BceResponse):
    """
    DescribeExperimentResultsStatisticsResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        evaluation_score_distribution=None,
        evaluation_success_count=None,
    ):
        """
        Initialize DescribeExperimentResultsStatisticsResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param evaluation_score_distribution: evaluation_score_distribution field
        :type evaluation_score_distribution: List[EvalScoreDistributionItem] (optional)

        :param evaluation_success_count: 成功评估的样本数。
        :type evaluation_success_count: int (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.evaluation_score_distribution = evaluation_score_distribution
        self.evaluation_success_count = evaluation_success_count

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
        if self.evaluation_score_distribution is not None:
            result['evaluationScoreDistribution'] = [i.to_dict() for i in self.evaluation_score_distribution]
        if self.evaluation_success_count is not None:
            result['evaluationSuccessCount'] = self.evaluation_success_count
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeExperimentResultsStatisticsResponse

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
        if m.get('evaluationScoreDistribution') is not None:
            self.evaluation_score_distribution = [
                EvalScoreDistributionItem().from_dict(i) for i in m.get('evaluationScoreDistribution')
            ]
        if m.get('evaluationSuccessCount') is not None:
            self.evaluation_success_count = m.get('evaluationSuccessCount')
        return self
