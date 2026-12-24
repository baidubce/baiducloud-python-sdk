"""
InsGroupStatus information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.ins_info import InsInfo

from baiducloud_python_sdk_aihc.models.ins_info import InsInfo


class InsGroupStatus(AbstractModel):
    """
    InsGroupStatus
    """

    def __init__(
        self,
        id=None,
        masters=None,
        workers=None,
        status=None,
        blocked=None,
        created_at=None,
        available_pods=None,
        total_pods=None,
    ):
        """
        Initialize InsGroupStatus instance.

        :param id: 实例组ID
        :type id: str (optional)

        :param masters: master 实例列表
        :type masters: List[InsInfo] (optional)

        :param workers: worker 实例列表
        :type workers: List[InsInfo] (optional)

        :param status: 实例组状态
        :type status: str (optional)

        :param blocked: 流量禁用状态
        :type blocked: bool (optional)

        :param created_at: 创建时间
        :type created_at: int (optional)

        :param available_pods: 该实例组内可用Pod数量
        :type available_pods: int (optional)

        :param total_pods: 该实例组内Pod总数
        :type total_pods: int (optional)
        """
        super().__init__()
        self.id = id
        self.masters = masters
        self.workers = workers
        self.status = status
        self.blocked = blocked
        self.created_at = created_at
        self.available_pods = available_pods
        self.total_pods = total_pods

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
        if self.id is not None:
            result['id'] = self.id
        if self.masters is not None:
            result['masters'] = [i.to_dict() for i in self.masters]
        if self.workers is not None:
            result['workers'] = [i.to_dict() for i in self.workers]
        if self.status is not None:
            result['status'] = self.status
        if self.blocked is not None:
            result['blocked'] = self.blocked
        if self.created_at is not None:
            result['createdAt'] = self.created_at
        if self.available_pods is not None:
            result['availablePods'] = self.available_pods
        if self.total_pods is not None:
            result['totalPods'] = self.total_pods
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InsGroupStatus

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('masters') is not None:
            self.masters = [InsInfo().from_dict(i) for i in m.get('masters')]
        if m.get('workers') is not None:
            self.workers = [InsInfo().from_dict(i) for i in m.get('workers')]
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('blocked') is not None:
            self.blocked = m.get('blocked')
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        if m.get('availablePods') is not None:
            self.available_pods = m.get('availablePods')
        if m.get('totalPods') is not None:
            self.total_pods = m.get('totalPods')
        return self
