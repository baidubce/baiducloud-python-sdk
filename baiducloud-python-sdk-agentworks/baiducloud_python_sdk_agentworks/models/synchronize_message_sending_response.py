"""
Request entity for SynchronizeMessageSendingResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_agentworks.models.part import Part


class SynchronizeMessageSendingResponse(BceResponse):
    """
    SynchronizeMessageSendingResponse
    """

    def __init__(self, parts=None):
        """
        Initialize SynchronizeMessageSendingResponse response.

        :param parts: 回复片段数组。思考型模型在 text 前会多一个 reasoning 段。
        :type parts: List[Part] (optional)
        """
        super().__init__()
        self.parts = parts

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
        if self.parts is not None:
            result['parts'] = [i.to_dict() for i in self.parts]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SynchronizeMessageSendingResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('parts') is not None:
            self.parts = [Part().from_dict(i) for i in m.get('parts')]
        return self
