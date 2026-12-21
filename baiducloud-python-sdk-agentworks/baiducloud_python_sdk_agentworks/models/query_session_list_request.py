"""
Request entity for QuerySessionListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QuerySessionListRequest(AbstractModel):
    """
    Request entity for QuerySessionListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, session_id=None, agent_id=None, actor_id=None, status=None, page_no=None, page_size=None):
        """
        Initialize QuerySessionListRequest request entity.

        :param session_id: 按会话 ID 精确筛选；省略或空串表示不按 ID 筛选。
        :type session_id: str (optional)

        :param agent_id: 按 Agent 精确过滤（ag- 前缀）。
        :type agent_id: str (optional)

        :param actor_id: 按会话归属的员工过滤，仅管理员可用。携带 Actor 头的调用方此字段被忽略，恒按头里的身份过滤。
        :type actor_id: str (optional)

        :param status: status parameter
        :type status: List[str] (optional)

        :param page_no: 页码，默认 1；负数返回 400。
        :type page_no: int (optional)

        :param page_size: 每页条数，默认 20，上限 100；负数或超限返回 400。
        :type page_size: int (optional)
        """
        super().__init__()
        self.session_id = session_id
        self.agent_id = agent_id
        self.actor_id = actor_id
        self.status = status
        self.page_no = page_no
        self.page_size = page_size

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
        if self.agent_id is not None:
            result['agentId'] = self.agent_id
        if self.actor_id is not None:
            result['actorId'] = self.actor_id
        if self.status is not None:
            result['status'] = self.status
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QuerySessionListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        if m.get('actorId') is not None:
            self.actor_id = m.get('actorId')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
