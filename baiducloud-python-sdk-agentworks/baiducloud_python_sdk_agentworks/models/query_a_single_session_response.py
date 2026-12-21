"""
Request entity for QueryASingleSessionResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class QueryASingleSessionResponse(BceResponse):
    """
    QueryASingleSessionResponse
    """

    def __init__(
        self,
        session_id=None,
        actor_id=None,
        status=None,
        ended=None,
        end_reason=None,
        title=None,
        expire_at=None,
        spec_version=None,
        stale=None,
    ):
        """
        Initialize QueryASingleSessionResponse response.

        :param session_id: 会话 ID。
        :type session_id: str (optional)

        :param actor_id: 会话归属的员工标识。
        :type actor_id: str (optional)

        :param status: 当前会话状态，含义同「查询会话列表」。
        :type status: str (optional)

        :param ended: 是否已结束，true 时不能继续对话。
        :type ended: bool (optional)

        :param end_reason: 结束原因，未结束时省略。
        :type end_reason: str (optional)

        :param title: 会话标题，尚无消息时为空串。
        :type title: str (optional)

        :param expire_at: 会话总 TTL 到期时间，Unix 毫秒时间戳。
        :type expire_at: int (optional)

        :param spec_version: 会话创建时快照的 Agent 定义版本。
        :type spec_version: int (optional)

        :param stale: 会话使用的定义版本是否已落后于 Agent 当前版本。
        :type stale: bool (optional)
        """
        super().__init__()
        self.session_id = session_id
        self.actor_id = actor_id
        self.status = status
        self.ended = ended
        self.end_reason = end_reason
        self.title = title
        self.expire_at = expire_at
        self.spec_version = spec_version
        self.stale = stale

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
        if self.actor_id is not None:
            result['actorId'] = self.actor_id
        if self.status is not None:
            result['status'] = self.status
        if self.ended is not None:
            result['ended'] = self.ended
        if self.end_reason is not None:
            result['endReason'] = self.end_reason
        if self.title is not None:
            result['title'] = self.title
        if self.expire_at is not None:
            result['expireAt'] = self.expire_at
        if self.spec_version is not None:
            result['specVersion'] = self.spec_version
        if self.stale is not None:
            result['stale'] = self.stale
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryASingleSessionResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('actorId') is not None:
            self.actor_id = m.get('actorId')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('ended') is not None:
            self.ended = m.get('ended')
        if m.get('endReason') is not None:
            self.end_reason = m.get('endReason')
        if m.get('title') is not None:
            self.title = m.get('title')
        if m.get('expireAt') is not None:
            self.expire_at = m.get('expireAt')
        if m.get('specVersion') is not None:
            self.spec_version = m.get('specVersion')
        if m.get('stale') is not None:
            self.stale = m.get('stale')
        return self
