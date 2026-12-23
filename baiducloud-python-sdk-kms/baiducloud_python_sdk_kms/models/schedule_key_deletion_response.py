"""
Response model for ScheduleKeyDeletionResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ScheduleKeyDeletionResponse(BceResponse):
    """
    ScheduleKeyDeletionResponse
    """

    def __init__(self, key_id=None, deletion_date=None):
        """
        Initialize ScheduleKeyDeletionResponse response.

        :param key_id: CMK ID。
        :type key_id: str (optional)

        :param deletion_date: 计划删除的具体时间。
        :type deletion_date: str (optional)
        """
        super().__init__()
        self.key_id = key_id
        self.deletion_date = deletion_date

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
        if self.key_id is not None:
            result['keyId'] = self.key_id
        if self.deletion_date is not None:
            result['deletionDate'] = self.deletion_date
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ScheduleKeyDeletionResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keyId') is not None:
            self.key_id = m.get('keyId')
        if m.get('deletionDate') is not None:
            self.deletion_date = m.get('deletionDate')
        return self
