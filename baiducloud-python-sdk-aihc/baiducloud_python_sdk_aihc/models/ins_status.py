"""
InsStatus information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InsStatus(AbstractModel):
    """
    InsStatus
    """

    def __init__(
        self,
        blocked=None,
        status=None,
        created_at=None,
        available_containers=None,
        total_containers=None,
        pod_ip=None,
        node_ip=None,
        reason=None,
    ):
        """
        Initialize InsStatus instance.

        :param blocked: 是否封锁流量
        :type blocked: bool (optional)

        :param status: status attribute
        :type status: str (optional)

        :param created_at: 实例创建时间
        :type created_at: int (optional)

        :param available_containers: 就绪的容器数量
        :type available_containers: int (optional)

        :param total_containers: 总容器数
        :type total_containers: int (optional)

        :param pod_ip: 实例IP
        :type pod_ip: str (optional)

        :param node_ip: 实例所在节点IP
        :type node_ip: str (optional)

        :param reason: pod级别的异常信息
        :type reason: str (optional)
        """
        super().__init__()
        self.blocked = blocked
        self.status = status
        self.created_at = created_at
        self.available_containers = available_containers
        self.total_containers = total_containers
        self.pod_ip = pod_ip
        self.node_ip = node_ip
        self.reason = reason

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
        if self.blocked is not None:
            result['blocked'] = self.blocked
        if self.status is not None:
            result['status'] = self.status
        if self.created_at is not None:
            result['createdAt'] = self.created_at
        if self.available_containers is not None:
            result['availableContainers'] = self.available_containers
        if self.total_containers is not None:
            result['totalContainers'] = self.total_containers
        if self.pod_ip is not None:
            result['podIP'] = self.pod_ip
        if self.node_ip is not None:
            result['nodeIP'] = self.node_ip
        if self.reason is not None:
            result['reason'] = self.reason
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InsStatus

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('blocked') is not None:
            self.blocked = m.get('blocked')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        if m.get('availableContainers') is not None:
            self.available_containers = m.get('availableContainers')
        if m.get('totalContainers') is not None:
            self.total_containers = m.get('totalContainers')
        if m.get('podIP') is not None:
            self.pod_ip = m.get('podIP')
        if m.get('nodeIP') is not None:
            self.node_ip = m.get('nodeIP')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        return self
