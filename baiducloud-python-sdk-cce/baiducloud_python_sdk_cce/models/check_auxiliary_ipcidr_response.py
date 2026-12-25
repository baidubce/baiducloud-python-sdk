"""
Response model for CheckAuxiliaryIPCIDRResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CheckAuxiliaryIPCIDRResponse(BceResponse):
    """
    CheckAuxiliaryIPCIDRResponse
    """

    def __init__(self, err_msg=None, is_conflict=None, request_id=None, is_auxiliary=None):
        """
        Initialize CheckAuxiliaryIPCIDRResponse response.

        :param err_msg: 错误信息。
        :type err_msg: str (optional)

        :param is_conflict: 是否存在冲突。
        :type is_conflict: bool (optional)

        :param request_id: 请求 ID，用于问题定位。
        :type request_id: str (optional)

        :param is_auxiliary: 启用 DataPath V2 时使用，用于判断是否为辅助网段。
        :type is_auxiliary: bool (optional)
        """
        super().__init__()
        self.err_msg = err_msg
        self.is_conflict = is_conflict
        self.request_id = request_id
        self.is_auxiliary = is_auxiliary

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
        if self.err_msg is not None:
            result['errMsg'] = self.err_msg
        if self.is_conflict is not None:
            result['isConflict'] = self.is_conflict
        if self.request_id is not None:
            result['requestID'] = self.request_id
        if self.is_auxiliary is not None:
            result['isAuxiliary'] = self.is_auxiliary
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CheckAuxiliaryIPCIDRResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('errMsg') is not None:
            self.err_msg = m.get('errMsg')
        if m.get('isConflict') is not None:
            self.is_conflict = m.get('isConflict')
        if m.get('requestID') is not None:
            self.request_id = m.get('requestID')
        if m.get('isAuxiliary') is not None:
            self.is_auxiliary = m.get('isAuxiliary')
        return self
