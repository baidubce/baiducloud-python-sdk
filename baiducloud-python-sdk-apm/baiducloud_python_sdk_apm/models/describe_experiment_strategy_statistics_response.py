"""
Response model for DescribeExperimentStrategyStatisticsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DescribeExperimentStrategyStatisticsResponse(BceResponse):
    """
    DescribeExperimentStrategyStatisticsResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        experiment_run_success_count=None,
        experiment_run_failed_count=None,
        experiment_run_avg_lantency=None,
        total_token_count=None,
    ):
        """
        Initialize DescribeExperimentStrategyStatisticsResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param experiment_run_success_count: 成功执行次数。
        :type experiment_run_success_count: int (optional)

        :param experiment_run_failed_count: 成功执行次数。
        :type experiment_run_failed_count: int (optional)

        :param experiment_run_avg_lantency: 平均执行耗时，单位为秒。
        :type experiment_run_avg_lantency: float (optional)

        :param total_token_count: 总token数。
        :type total_token_count: int (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.experiment_run_success_count = experiment_run_success_count
        self.experiment_run_failed_count = experiment_run_failed_count
        self.experiment_run_avg_lantency = experiment_run_avg_lantency
        self.total_token_count = total_token_count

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
        if self.experiment_run_success_count is not None:
            result['experimentRunSuccessCount'] = self.experiment_run_success_count
        if self.experiment_run_failed_count is not None:
            result['experimentRunFailedCount'] = self.experiment_run_failed_count
        if self.experiment_run_avg_lantency is not None:
            result['experimentRunAvgLantency'] = self.experiment_run_avg_lantency
        if self.total_token_count is not None:
            result['totalTokenCount'] = self.total_token_count
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeExperimentStrategyStatisticsResponse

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
        if m.get('experimentRunSuccessCount') is not None:
            self.experiment_run_success_count = m.get('experimentRunSuccessCount')
        if m.get('experimentRunFailedCount') is not None:
            self.experiment_run_failed_count = m.get('experimentRunFailedCount')
        if m.get('experimentRunAvgLantency') is not None:
            self.experiment_run_avg_lantency = m.get('experimentRunAvgLantency')
        if m.get('totalTokenCount') is not None:
            self.total_token_count = m.get('totalTokenCount')
        return self
