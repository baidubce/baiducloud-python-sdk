"""
Request entity for CancelTurnResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CancelTurnResponse(BceResponse):
    """
    CancelTurnResponse
    """

    def __init__(self, cancel_requested=None):
        """
        Initialize CancelTurnResponse response.

        :param cancel_requested: true 表示取消信号已投递（当前有进行中的轮次）；false 表示当前没有进行中的轮次。
        :type cancel_requested: bool (optional)
        """
        super().__init__()
        self.cancel_requested = cancel_requested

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
        if self.cancel_requested is not None:
            result['cancelRequested'] = self.cancel_requested
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CancelTurnResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('cancelRequested') is not None:
            self.cancel_requested = m.get('cancelRequested')
        return self
