"""
Request entity for QueryASingleChatRecordRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryASingleChatRecordRequest(AbstractModel):
    """
    Request entity for QueryASingleChatRecordRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, session_id, message_id):
        """
        Initialize QueryASingleChatRecordRequest request entity.

        :param session_id: 会话 ID。
        :type session_id: str (required)

        :param message_id: 记录 ID。
        :type message_id: str (required)
        """
        super().__init__()
        self.session_id = session_id
        self.message_id = message_id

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
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.message_id is not None:
            result['messageId'] = self.message_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryASingleChatRecordRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('messageId') is not None:
            self.message_id = m.get('messageId')
        return self
