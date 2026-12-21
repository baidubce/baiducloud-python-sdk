"""
SessionBriefResp information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SessionBriefResp(AbstractModel):
    """
    SessionBriefResp
    """

    def __init__(
        self,
        session_id=None,
        title=None,
        agent_id=None,
        actor_id=None,
        session_type=None,
        status=None,
        end_reason=None,
        ended=None,
        spec_version=None,
        history_status=None,
        create_time=None,
        last_active_time=None,
        expire_time=None,
        harness_type=None,
        sandbox_platform=None,
    ):
        """
        Initialize SessionBriefResp instance.

        :param session_id: 会话 ID。
        :type session_id: str (optional)

        :param title: 会话标题，尚未生成时为空串。
        :type title: str (optional)

        :param agent_id: 所属 Agent 资源 ID（ag- 前缀），建会话时记录。
        :type agent_id: str (optional)

        :param actor_id: 会话归属的员工标识。
        :type actor_id: str (optional)

        :param session_type: NORMAL 或 DEBUG。
        :type session_type: str (optional)

        :param status: status attribute
        :type status: str (optional)

        :param end_reason: 结束原因，活跃会话为空串。取值见「查询会话列表」的结束原因表。
        :type end_reason: str (optional)

        :param ended: 是否已结束或已回收。
        :type ended: bool (optional)

        :param spec_version: 会话创建时快照的 Agent 定义版本。
        :type spec_version: int (optional)

        :param history_status: 聊天记录录制状态：空串表示未录制，RECORDED 表示可查。
        :type history_status: str (optional)

        :param create_time: 创建时间，RFC3339 UTC。
        :type create_time: str (optional)

        :param last_active_time: 最后活跃时间，RFC3339 UTC，可用于计算空闲时长。
        :type last_active_time: str (optional)

        :param expire_time: 当前状态的调度截止时间，不代表会话总 TTL。
        :type expire_time: str (optional)

        :param harness_type: 内核类型。
        :type harness_type: str (optional)

        :param sandbox_platform: 会话所用的沙箱平台。
        :type sandbox_platform: str (optional)
        """
        super().__init__()
        self.session_id = session_id
        self.title = title
        self.agent_id = agent_id
        self.actor_id = actor_id
        self.session_type = session_type
        self.status = status
        self.end_reason = end_reason
        self.ended = ended
        self.spec_version = spec_version
        self.history_status = history_status
        self.create_time = create_time
        self.last_active_time = last_active_time
        self.expire_time = expire_time
        self.harness_type = harness_type
        self.sandbox_platform = sandbox_platform

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.title is not None:
            result['title'] = self.title
        if self.agent_id is not None:
            result['agentId'] = self.agent_id
        if self.actor_id is not None:
            result['actorId'] = self.actor_id
        if self.session_type is not None:
            result['sessionType'] = self.session_type
        if self.status is not None:
            result['status'] = self.status
        if self.end_reason is not None:
            result['endReason'] = self.end_reason
        if self.ended is not None:
            result['ended'] = self.ended
        if self.spec_version is not None:
            result['specVersion'] = self.spec_version
        if self.history_status is not None:
            result['historyStatus'] = self.history_status
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.last_active_time is not None:
            result['lastActiveTime'] = self.last_active_time
        if self.expire_time is not None:
            result['expireTime'] = self.expire_time
        if self.harness_type is not None:
            result['harnessType'] = self.harness_type
        if self.sandbox_platform is not None:
            result['sandboxPlatform'] = self.sandbox_platform
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SessionBriefResp

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('title') is not None:
            self.title = m.get('title')
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        if m.get('actorId') is not None:
            self.actor_id = m.get('actorId')
        if m.get('sessionType') is not None:
            self.session_type = m.get('sessionType')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('endReason') is not None:
            self.end_reason = m.get('endReason')
        if m.get('ended') is not None:
            self.ended = m.get('ended')
        if m.get('specVersion') is not None:
            self.spec_version = m.get('specVersion')
        if m.get('historyStatus') is not None:
            self.history_status = m.get('historyStatus')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('lastActiveTime') is not None:
            self.last_active_time = m.get('lastActiveTime')
        if m.get('expireTime') is not None:
            self.expire_time = m.get('expireTime')
        if m.get('harnessType') is not None:
            self.harness_type = m.get('harnessType')
        if m.get('sandboxPlatform') is not None:
            self.sandbox_platform = m.get('sandboxPlatform')
        return self
