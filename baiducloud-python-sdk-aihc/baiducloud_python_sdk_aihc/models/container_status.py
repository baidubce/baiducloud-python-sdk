"""
ContainerStatus information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ContainerStatus(AbstractModel):
    """
    ContainerStatus
    """

    def __init__(self, container_status=None, created_at=None, reason=None):
        """
        Initialize ContainerStatus instance.

        :param container_status: 容器状态信息，包括Waiting
        :type container_status: str (optional)

        :param created_at: 状态开始时间，Running状态和Terminated状态返回
        :type created_at: int (optional)

        :param reason: 状态原因，容器 Waiting 或 Terminated 时返回
        :type reason: str (optional)
        """
        super().__init__()
        self.container_status = container_status
        self.created_at = created_at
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
        if self.container_status is not None:
            result['containerStatus'] = self.container_status
        if self.created_at is not None:
            result['createdAt'] = self.created_at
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
        :rtype: ContainerStatus

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('containerStatus') is not None:
            self.container_status = m.get('containerStatus')
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        return self
