"""
Request entity for DescribeAnnotationRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeAnnotationRequest(AbstractModel):
    """
    Request entity for DescribeAnnotationRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, trace_id):
        """
        Initialize DescribeAnnotationRequest request entity.

        :param trace_id: 要查询的 Trace ID。
        :type trace_id: str (required)
        """
        super().__init__()
        self.trace_id = trace_id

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
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeAnnotationRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        return self
