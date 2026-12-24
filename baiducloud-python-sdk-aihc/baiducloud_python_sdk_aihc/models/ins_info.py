"""
InsInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.ins_status import InsStatus

from baiducloud_python_sdk_aihc.models.container_info import ContainerInfo


class InsInfo(AbstractModel):
    """
    InsInfo
    """

    def __init__(self, instance_id=None, status=None, containers=None, hazard=None):
        """
        Initialize InsInfo instance.

        :param instance_id: 实例ID
        :type instance_id: str (optional)

        :param status: status attribute
        :type status: InsStatus (optional)

        :param containers: 容器信息
        :type containers: List[ContainerInfo] (optional)

        :param hazard: 是否存在坏卡风险，仅为true时返回
        :type hazard: bool (optional)
        """
        super().__init__()
        self.instance_id = instance_id
        self.status = status
        self.containers = containers
        self.hazard = hazard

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
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id
        if self.status is not None:
            result['status'] = self.status.to_dict()
        if self.containers is not None:
            result['containers'] = [i.to_dict() for i in self.containers]
        if self.hazard is not None:
            result['hazard'] = self.hazard
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InsInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('status') is not None:
            self.status = InsStatus().from_dict(m.get('status'))
        if m.get('containers') is not None:
            self.containers = [ContainerInfo().from_dict(i) for i in m.get('containers')]
        if m.get('hazard') is not None:
            self.hazard = m.get('hazard')
        return self
