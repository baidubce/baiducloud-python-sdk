"""
ExperimentRunStatisticsRequest information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExperimentRunStatisticsRequest(AbstractModel):
    """
    ExperimentRunStatisticsRequest
    """

    def __init__(
        self, success_result_count=None, failed_result_count=None, input_token_count=None, output_token_count=None
    ):
        """
        Initialize ExperimentRunStatisticsRequest instance.

        :param success_result_count: 成功结果数，必填。
        :type success_result_count: int (optional)

        :param failed_result_count: 失败结果数，必填。
        :type failed_result_count: int (optional)

        :param input_token_count: 输入token数，必填。
        :type input_token_count: int (optional)

        :param output_token_count: 输出token数，必填。
        :type output_token_count: int (optional)
        """
        super().__init__()
        self.success_result_count = success_result_count
        self.failed_result_count = failed_result_count
        self.input_token_count = input_token_count
        self.output_token_count = output_token_count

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
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentRunStatisticsRequest

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('successResultCount') is not None:
            self.success_result_count = m.get('successResultCount')
        if m.get('failedResultCount') is not None:
            self.failed_result_count = m.get('failedResultCount')
        if m.get('inputTokenCount') is not None:
            self.input_token_count = m.get('inputTokenCount')
        if m.get('outputTokenCount') is not None:
            self.output_token_count = m.get('outputTokenCount')
        return self
