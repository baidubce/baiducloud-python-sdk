"""
ServiceGroupBrief information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ServiceGroupBrief(AbstractModel):
    """
    ServiceGroupBrief
    """

    def __init__(
        self,
        id=None,
        group_name=None,
        resource_pool_id=None,
        resource_pool_type=None,
        creator=None,
        created_at=None,
        updated_at=None,
        description=None,
        traffic_strategy_id=None,
        traffic_strategy_port=None,
    ):
        """
        Initialize ServiceGroupBrief instance.

        :param id: 服务组ID
        :type id: str (optional)

        :param group_name: 服务组名称
        :type group_name: str (optional)

        :param resource_pool_id: 资源池ID，由后端根据队列自动填写
        :type resource_pool_id: str (optional)

        :param resource_pool_type: 资源池类型，固定为serverless
        :type resource_pool_type: str (optional)

        :param creator: 创建者，即发起创建请求的IAM用户名
        :type creator: str (optional)

        :param created_at: 创建时间，Unix秒
        :type created_at: int (optional)

        :param updated_at: 更新时间，Unix秒
        :type updated_at: int (optional)

        :param description: 服务组描述，为空时不返回
        :type description: str (optional)

        :param traffic_strategy_id: 关联的流量策略ID，没有关联时不返回
        :type traffic_strategy_id: str (optional)

        :param traffic_strategy_port: 流量策略端口，没有关联时不返回
        :type traffic_strategy_port: int (optional)
        """
        super().__init__()
        self.id = id
        self.group_name = group_name
        self.resource_pool_id = resource_pool_id
        self.resource_pool_type = resource_pool_type
        self.creator = creator
        self.created_at = created_at
        self.updated_at = updated_at
        self.description = description
        self.traffic_strategy_id = traffic_strategy_id
        self.traffic_strategy_port = traffic_strategy_port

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
        if self.group_name is not None:
            result['groupName'] = self.group_name
        if self.resource_pool_id is not None:
            result['resourcePoolId'] = self.resource_pool_id
        if self.resource_pool_type is not None:
            result['resourcePoolType'] = self.resource_pool_type
        if self.creator is not None:
            result['creator'] = self.creator
        if self.created_at is not None:
            result['createdAt'] = self.created_at
        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at
        if self.description is not None:
            result['description'] = self.description
        if self.traffic_strategy_id is not None:
            result['trafficStrategyId'] = self.traffic_strategy_id
        if self.traffic_strategy_port is not None:
            result['trafficStrategyPort'] = self.traffic_strategy_port
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ServiceGroupBrief

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')
        if m.get('resourcePoolId') is not None:
            self.resource_pool_id = m.get('resourcePoolId')
        if m.get('resourcePoolType') is not None:
            self.resource_pool_type = m.get('resourcePoolType')
        if m.get('creator') is not None:
            self.creator = m.get('creator')
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')
        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('trafficStrategyId') is not None:
            self.traffic_strategy_id = m.get('trafficStrategyId')
        if m.get('trafficStrategyPort') is not None:
            self.traffic_strategy_port = m.get('trafficStrategyPort')
        return self
