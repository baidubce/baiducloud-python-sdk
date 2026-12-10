"""
Request entity for StartAnalysisResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class StartAnalysisResponse(BceResponse):
    """
    StartAnalysisResponse
    """

    def __init__(self, report_id=None):
        """
        Initialize StartAnalysisResponse response.

        :param report_id: 分析报告ID
        :type report_id: str (optional)
        """
        super().__init__()
        self.report_id = report_id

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
        if self.report_id is not None:
            result['reportId'] = self.report_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: StartAnalysisResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('reportId') is not None:
            self.report_id = m.get('reportId')
        return self
