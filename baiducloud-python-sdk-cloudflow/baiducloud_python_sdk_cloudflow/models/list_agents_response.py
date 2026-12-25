"""
Response model for ListAgentsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ListAgentsResponse(BceResponse):
    """
    ListAgentsResponse
    """

    def __init__(
        self,
        success=None,
        total_count=None,
        result=None,
        result_name=None,
        result_version=None,
        result_online=None,
        result_last_heartbeat_time=None,
        result_remote_addr=None,
        result_owned_task_count=None,
    ):
        """
        Initialize ListAgentsResponse response.

        :param success: 请求是否成功
        :type success: bool (optional)

        :param total_count: Agent 数量
        :type total_count: int (optional)

        :param result: Agent 列表
        :type result: List[object] (optional)

        :param result_name: Agent 名称，同一用户内唯一
        :type result_name: str (optional)

        :param result_version: Agent 最近一次注册时上报的版本号
        :type result_version: str (optional)

        :param result_online: 是否在线
        :type result_online: bool (optional)

        :param result_last_heartbeat_time: 最后心跳时间（Unix时间戳，秒），说明见下文
        :type result_last_heartbeat_time: int (optional)

        :param result_remote_addr: Agent 最近一次注册时的来源地址
        :type result_remote_addr: str (optional)

        :param result_owned_task_count: 归该 Agent 执行的未删除任务数
        :type result_owned_task_count: int (optional)
        """
        super().__init__()
        self.success = success
        self.total_count = total_count
        self.result = result
        self.result_name = result_name
        self.result_version = result_version
        self.result_online = result_online
        self.result_last_heartbeat_time = result_last_heartbeat_time
        self.result_remote_addr = result_remote_addr
        self.result_owned_task_count = result_owned_task_count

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
        if self.success is not None:
            result['success'] = self.success
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.result is not None:
            result['result'] = self.result
        if self.result_name is not None:
            result['result[].name'] = self.result_name
        if self.result_version is not None:
            result['result[].version'] = self.result_version
        if self.result_online is not None:
            result['result[].online'] = self.result_online
        if self.result_last_heartbeat_time is not None:
            result['result[].lastHeartbeatTime'] = self.result_last_heartbeat_time
        if self.result_remote_addr is not None:
            result['result[].remoteAddr'] = self.result_remote_addr
        if self.result_owned_task_count is not None:
            result['result[].ownedTaskCount'] = self.result_owned_task_count
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListAgentsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('result[].name') is not None:
            self.result_name = m.get('result[].name')
        if m.get('result[].version') is not None:
            self.result_version = m.get('result[].version')
        if m.get('result[].online') is not None:
            self.result_online = m.get('result[].online')
        if m.get('result[].lastHeartbeatTime') is not None:
            self.result_last_heartbeat_time = m.get('result[].lastHeartbeatTime')
        if m.get('result[].remoteAddr') is not None:
            self.result_remote_addr = m.get('result[].remoteAddr')
        if m.get('result[].ownedTaskCount') is not None:
            self.result_owned_task_count = m.get('result[].ownedTaskCount')
        return self
