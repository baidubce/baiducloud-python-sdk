"""
Request entity for CancelTurnRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CancelTurnRequest(AbstractModel):
    """
    Request entity for CancelTurnRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, session_id):
        """
        Initialize CancelTurnRequest request entity.

        :param session_id: 会话 ID。缺失或为空返回 400 InvalidArgument。
        :type session_id: str (required)
        """
        super().__init__()
        self.session_id = session_id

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CancelTurnRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        return self
