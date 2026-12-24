"""
RoleBrief information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.resource_spec import ResourceSpec

from baiducloud_python_sdk_aihc.models.service_brief_stat import ServiceBriefStat


class RoleBrief(AbstractModel):
    """
    RoleBrief
    """

    def __init__(
        self,
        id=None,
        role_name=None,
        workload_type=None,
        resource_spec=None,
        brief_stat=None,
        created_at=None,
        updated_at=None,
    ):
        """
        Initialize RoleBrief instance.

        :param id: 角色对应的服务ID
        :type id: str (optional)

        :param role_name: 角色名
        :type role_name: str (optional)

        :param workload_type: 工作负载类型，为空时不返回
        :type workload_type: str (optional)

        :param resource_spec: resource_spec attribute
        :type resource_spec: ResourceSpec (optional)

        :param brief_stat: brief_stat attribute
        :type brief_stat: ServiceBriefStat (optional)

        :param created_at: 创建时间，Unix秒
        :type created_at: int (optional)

        :param updated_at: 更新时间，Unix秒
        :type updated_at: int (optional)
        """
        super().__init__()
        self.id = id
        self.role_name = role_name
        self.workload_type = workload_type
        self.resource_spec = resource_spec
        self.brief_stat = brief_stat
        self.created_at = created_at
        self.updated_at = updated_at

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
        if self.role_name is not None:
            result['roleName'] = self.role_name
        if self.workload_type is not None:
            result['workloadType'] = self.workload_type
        if self.resource_spec is not None:
            result['resourceSpec'] = self.resource_spec.to_dict()
        if self.brief_stat is not None:
            result['briefStat'] = self.brief_stat.to_dict()
        if self.created_at is not None:
            result['createdAt'] = self.created_at
        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RoleBrief

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('roleName') is not None:
            self.role_name = m.get('roleName')
        if m.get('workloadType') is not None:
            self.workload_type = m.get('workloadType')
        if m.get('resourceSpec') is not None:
            self.resource_spec = ResourceSpec().from_dict(m.get('resourceSpec'))
        if m.get('briefStat') is not None:
            self.brief_stat = ServiceBriefStat().from_dict(m.get('briefStat'))
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')
        return self
