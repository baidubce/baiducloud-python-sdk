"""
Request entity for DescribeEvaluationRunOverviewRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeEvaluationRunOverviewRequest(AbstractModel):
    """
    Request entity for DescribeEvaluationRunOverviewRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, evaluation_run_id, begin_timestamp, end_timestamp):
        """
        Initialize DescribeEvaluationRunOverviewRequest request entity.

        :param evaluation_run_id: 评估任务ID。
        :type evaluation_run_id: str (required)

        :param begin_timestamp: 开始时间，Unix 毫秒时间戳。
        :type begin_timestamp: int (required)

        :param end_timestamp: 结束时间，Unix 毫秒时间戳。
        :type end_timestamp: int (required)
        """
        super().__init__()
        self.evaluation_run_id = evaluation_run_id
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp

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
        if self.evaluation_run_id is not None:
            result['evaluationRunId'] = self.evaluation_run_id
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeEvaluationRunOverviewRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('evaluationRunId') is not None:
            self.evaluation_run_id = m.get('evaluationRunId')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        return self
