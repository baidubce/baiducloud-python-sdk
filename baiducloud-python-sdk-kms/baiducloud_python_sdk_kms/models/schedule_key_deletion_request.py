"""
Request entity for ScheduleKeyDeletionRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ScheduleKeyDeletionRequest(AbstractModel):
    """
    Request entity for ScheduleKeyDeletionRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, key_id, pending_window_in_days):
        """
        Initialize ScheduleKeyDeletionRequest request entity.

        :param key_id: CMK ID。
        :type key_id: str (required)

        :param pending_window_in_days: 等待窗口，7–30 天。官网提到默认 30 天，但官网参数表和 CLI schema 均标为必填，CLI 不补默认值。
        :type pending_window_in_days: int (required)
        """
        super().__init__()
        self.key_id = key_id
        self.pending_window_in_days = pending_window_in_days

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
        if self.key_id is not None:
            result['keyId'] = self.key_id
        if self.pending_window_in_days is not None:
            result['pendingWindowInDays'] = self.pending_window_in_days
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ScheduleKeyDeletionRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('pendingWindowInDays') is not None:
            self.pending_window_in_days = m.get('pendingWindowInDays')
        return self
