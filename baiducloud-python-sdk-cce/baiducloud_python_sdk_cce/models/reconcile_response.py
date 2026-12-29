"""
ReconcileResponse information
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ReconcileResponse(BceResponse):
    """
    ReconcileResponse
    """

    def __init__(self, code=None, message=None, trace_id=None, suggestion=None):
        """
        Initialize ReconcileResponse instance.

        :param code: 响应码
        :type code: str (optional)

        :param message: 响应信息
        :type message: str (optional)

        :param trace_id: 请求 ID, 问题定位提供该 ID
        :type trace_id: str (optional)

        :param suggestion: 建议信息
        :type suggestion: int (optional)
        """
        super().__init__()
        self.code = code
        self.message = message
        self.trace_id = trace_id
        self.suggestion = suggestion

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
        if self.code is not None:
            result['code'] = self.code
        if self.message is not None:
            result['message'] = self.message
        if self.trace_id is not None:
            result['traceID'] = self.trace_id
        if self.suggestion is not None:
            result['suggestion'] = self.suggestion
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ReconcileResponse

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('traceID') is not None:
            self.trace_id = m.get('traceID')
        if m.get('suggestion') is not None:
            self.suggestion = m.get('suggestion')
        return self
