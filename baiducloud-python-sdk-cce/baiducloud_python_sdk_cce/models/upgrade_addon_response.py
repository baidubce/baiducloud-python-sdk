"""
UpgradeAddonResponse information
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class UpgradeAddonResponse(BceResponse):
    """
    UpgradeAddonResponse
    """

    def __init__(self, request_id=None, code=None, message=None):
        """
        Initialize UpgradeAddonResponse instance.

        :param request_id: 请求 ID，问题定位提供该 ID
        :type request_id: str (optional)

        :param code: 错误代码，仅在请求失败时存在
        :type code: str (optional)

        :param message: 错误信息，仅在请求失败时存在
        :type message: str (optional)
        """
        super().__init__()
        self.request_id = request_id
        self.code = code
        self.message = message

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
        if self.request_id is not None:
            result['requestID'] = self.request_id
        if self.code is not None:
            result['code'] = self.code
        if self.message is not None:
            result['message'] = self.message
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpgradeAddonResponse

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('requestID') is not None:
            self.request_id = m.get('requestID')
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        return self
