"""
ExportCompareExperimentResultsResponse information
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


# File stream handling - body field will be handled separately


class ExportCompareExperimentResultsResponse(BceResponse):
    """
    ExportCompareExperimentResultsResponse
    """

    def __init__(self, object_content=None):
        """
        Initialize ExportCompareExperimentResultsResponse instance.

        :param object_content: 响应数据流
        :type object_content: bytearray (optional)
        """
        super().__init__()
        self.object_content = object_content

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        Includes metadata from the parent BceResponse class.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExportCompareExperimentResultsResponse

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        return self
