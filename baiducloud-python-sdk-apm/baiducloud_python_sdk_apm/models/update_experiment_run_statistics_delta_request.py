"""
Request entity for UpdateExperimentRunStatisticsDeltaRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateExperimentRunStatisticsDeltaRequest(AbstractModel):
    """
    Request entity for UpdateExperimentRunStatisticsDeltaRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, id, success_result_count=None, failed_result_count=None, input_token_count=None, output_token_count=None
    ):
        """
        Initialize UpdateExperimentRunStatisticsDeltaRequest request entity.

        :param id: 实验记录 ID。
        :type id: str (required)

        :param success_result_count: 以下统计值为*增量*更新，统计结果将累加到总量之中 成功结果数。
        :type success_result_count: int (optional)

        :param failed_result_count: 失败结果数。
        :type failed_result_count: int (optional)

        :param input_token_count: 输入token数。
        :type input_token_count: int (optional)

        :param output_token_count: 输出token数。
        :type output_token_count: int (optional)
        """
        super().__init__()
        self.id = id
        self.success_result_count = success_result_count
        self.failed_result_count = failed_result_count
        self.input_token_count = input_token_count
        self.output_token_count = output_token_count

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
        if self.id is not None:
            result['id'] = self.id
        if self.success_result_count is not None:
            result['successResultCount'] = self.success_result_count
        if self.failed_result_count is not None:
            result['failedResultCount'] = self.failed_result_count
        if self.input_token_count is not None:
            result['inputTokenCount'] = self.input_token_count
        if self.output_token_count is not None:
            result['outputTokenCount'] = self.output_token_count
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateExperimentRunStatisticsDeltaRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('successResultCount') is not None:
            self.success_result_count = m.get('successResultCount')
        if m.get('failedResultCount') is not None:
            self.failed_result_count = m.get('failedResultCount')
        if m.get('inputTokenCount') is not None:
            self.input_token_count = m.get('inputTokenCount')
        if m.get('outputTokenCount') is not None:
            self.output_token_count = m.get('outputTokenCount')
        return self
