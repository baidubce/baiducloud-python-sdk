"""
Request entity for CreateSessionResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CreateSessionResponse(BceResponse):
    """
    CreateSessionResponse
    """

    def __init__(self, session_id=None, status=None, expire_at=None, reused=None):
        """
        Initialize CreateSessionResponse response.

        :param session_id: 会话 ID，受理后已落库，可查询或删除。
        :type session_id: str (optional)

        :param status: 首次受理返回 CREATING；幂等重放返回该会话当前状态。
        :type status: str (optional)

        :param expire_at: 会话总 TTL 到期时间，Unix 毫秒时间戳，不是初始化完成的预计时间。
        :type expire_at: int (optional)

        :param reused: 是否复用了同一幂等键对应的既有会话。
        :type reused: bool (optional)
        """
        super().__init__()
        self.session_id = session_id
        self.status = status
        self.expire_at = expire_at
        self.reused = reused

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
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.status is not None:
            result['status'] = self.status
        if self.expire_at is not None:
            result['expireAt'] = self.expire_at
        if self.reused is not None:
            result['reused'] = self.reused
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateSessionResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('expireAt') is not None:
            self.expire_at = m.get('expireAt')
        if m.get('reused') is not None:
            self.reused = m.get('reused')
        return self
