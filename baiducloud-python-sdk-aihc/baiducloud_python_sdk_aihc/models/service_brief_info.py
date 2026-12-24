"""
ServiceBriefInfo information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.resource_spec import ResourceSpec

from baiducloud_python_sdk_aihc.models.hpa_conf import HPAConf

from baiducloud_python_sdk_aihc.models.web_domain_conf import WebDomainConf


class ServiceBriefInfo(AbstractModel):
    """
    ServiceBriefInfo
    """

    def __init__(
        self,
        id=None,
        name=None,
        resource_pool_id=None,
        resource_pool_name=None,
        queue_name=None,
        region=None,
        public_access=None,
        creator=None,
        network_type=None,
        created_at=None,
        updated_at=None,
        resource_pool_type=None,
        workload_type=None,
        resource_spec=None,
        hpa=None,
        has_web_port=None,
        web_port=None,
        web_domain=None,
        description=None,
    ):
        """
        Initialize ServiceBriefInfo instance.

        :param id: 服务ID
        :type id: str (optional)

        :param name: 服务名称
        :type name: str (optional)

        :param resource_pool_id: 资源池ID
        :type resource_pool_id: str (optional)

        :param resource_pool_name: 资源池名称
        :type resource_pool_name: str (optional)

        :param queue_name: 队列名
        :type queue_name: str (optional)

        :param region: 资源池所在地域
        :type region: str (optional)

        :param public_access: 公网访问开关
        :type public_access: bool (optional)

        :param creator: 服务创建人
        :type creator: str (optional)

        :param network_type: 网络类型
        :type network_type: str (optional)

        :param created_at: 创建时间
        :type created_at: int (optional)

        :param updated_at: 更新时间
        :type updated_at: int (optional)

        :param resource_pool_type: 资源池类型
        :type resource_pool_type: str (optional)

        :param workload_type: 负载类型,fed 或 \"\"，单机用\"\"，分布式推理使用fed
        :type workload_type: str (optional)

        :param resource_spec: resource_spec attribute
        :type resource_spec: ResourceSpec (optional)

        :param hpa: hpa attribute
        :type hpa: HPAConf (optional)

        :param has_web_port: 是否配置Web端口，未配置时可能不返回
        :type has_web_port: bool (optional)

        :param web_port: Web端口，未配置时可能不返回
        :type web_port: int (optional)

        :param web_domain: web_domain attribute
        :type web_domain: WebDomainConf (optional)

        :param description: 服务描述，未配置时可能不返回
        :type description: str (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.resource_pool_id = resource_pool_id
        self.resource_pool_name = resource_pool_name
        self.queue_name = queue_name
        self.region = region
        self.public_access = public_access
        self.creator = creator
        self.network_type = network_type
        self.created_at = created_at
        self.updated_at = updated_at
        self.resource_pool_type = resource_pool_type
        self.workload_type = workload_type
        self.resource_spec = resource_spec
        self.hpa = hpa
        self.has_web_port = has_web_port
        self.web_port = web_port
        self.web_domain = web_domain
        self.description = description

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
        if self.name is not None:
            result['name'] = self.name
        if self.resource_pool_id is not None:
            result['resourcePoolId'] = self.resource_pool_id
        if self.resource_pool_name is not None:
            result['resourcePoolName'] = self.resource_pool_name
        if self.queue_name is not None:
            result['queueName'] = self.queue_name
        if self.region is not None:
            result['region'] = self.region
        if self.public_access is not None:
            result['publicAccess'] = self.public_access
        if self.creator is not None:
            result['creator'] = self.creator
        if self.network_type is not None:
            result['networkType'] = self.network_type
        if self.created_at is not None:
            result['createdAt'] = self.created_at
        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at
        if self.resource_pool_type is not None:
            result['resourcePoolType'] = self.resource_pool_type
        if self.workload_type is not None:
            result['workloadType'] = self.workload_type
        if self.resource_spec is not None:
            result['resourceSpec'] = self.resource_spec.to_dict()
        if self.hpa is not None:
            result['hpa'] = self.hpa.to_dict()
        if self.has_web_port is not None:
            result['hasWebPort'] = self.has_web_port
        if self.web_port is not None:
            result['webPort'] = self.web_port
        if self.web_domain is not None:
            result['webDomain'] = self.web_domain.to_dict()
        if self.description is not None:
            result['description'] = self.description
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ServiceBriefInfo

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('resourcePoolId') is not None:
            self.resource_pool_id = m.get('resourcePoolId')
        if m.get('resourcePoolName') is not None:
            self.resource_pool_name = m.get('resourcePoolName')
        if m.get('queueName') is not None:
            self.queue_name = m.get('queueName')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('publicAccess') is not None:
            self.public_access = m.get('publicAccess')
        if m.get('creator') is not None:
            self.creator = m.get('creator')
        if m.get('networkType') is not None:
            self.network_type = m.get('networkType')
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')
        if m.get('resourcePoolType') is not None:
            self.resource_pool_type = m.get('resourcePoolType')
        if m.get('workloadType') is not None:
            self.workload_type = m.get('workloadType')
        if m.get('resourceSpec') is not None:
            self.resource_spec = ResourceSpec().from_dict(m.get('resourceSpec'))
        if m.get('hpa') is not None:
            self.hpa = HPAConf().from_dict(m.get('hpa'))
        if m.get('hasWebPort') is not None:
            self.has_web_port = m.get('hasWebPort')
        if m.get('webPort') is not None:
            self.web_port = m.get('webPort')
        if m.get('webDomain') is not None:
            self.web_domain = WebDomainConf().from_dict(m.get('webDomain'))
        if m.get('description') is not None:
            self.description = m.get('description')
        return self
