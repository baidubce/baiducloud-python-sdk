"""
Request entity for ObtainRecoverableTimeIntervalsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ObtainRecoverableTimeIntervalsResponse(BceResponse):
    """
    ObtainRecoverableTimeIntervalsResponse
    """

    def __init__(self, recovable_time_range=None):
        """
        Initialize ObtainRecoverableTimeIntervalsResponse response.

        :param recovable_time_range: 可恢复的时间段列表
        :type recovable_time_range: List[object] (optional)
        """
        super().__init__()
        self.recovable_time_range = recovable_time_range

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
        if self.recovable_time_range is not None:
            result['recovableTimeRange'] = self.recovable_time_range
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ObtainRecoverableTimeIntervalsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('recovableTimeRange') is not None:
            self.recovable_time_range = m.get('recovableTimeRange')
        return self
