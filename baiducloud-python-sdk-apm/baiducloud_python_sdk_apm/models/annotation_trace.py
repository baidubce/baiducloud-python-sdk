"""
AnnotationTrace information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AnnotationTrace(AbstractModel):
    """
    AnnotationTrace
    """

    def __init__(self, trace_id=None, start_time=None, end_time=None):
        """
        Initialize AnnotationTrace instance.

        :param trace_id: 必填。
        :type trace_id: str (optional)

        :param start_time: 必填，该 Trace 的开始时间。
        :type start_time: str (optional)

        :param end_time: 必填，该 Trace 的结束时间。
        :type end_time: str (optional)
        """
        super().__init__()
        self.trace_id = trace_id
        self.start_time = start_time
        self.end_time = end_time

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
        if self.trace_id is not None:
            result['traceId'] = self.trace_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AnnotationTrace

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        return self
