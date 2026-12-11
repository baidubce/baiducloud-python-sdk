"""
TrafficMirrorRuleGroup information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_nds.models.traffic_mirror_rule import TrafficMirrorRule

from baiducloud_python_sdk_nds.models.traffic_mirror_rule import TrafficMirrorRule


class TrafficMirrorRuleGroup(AbstractModel):
    """
    TrafficMirrorRuleGroup
    """

    def __init__(
        self,
        traffic_mirror_rule_group_id=None,
        name=None,
        description=None,
        ingress_rules=None,
        egress_rules=None,
        binded_mirror_session_ids=None,
        created_time=None,
    ):
        """
        Initialize TrafficMirrorRuleGroup instance.

        :param traffic_mirror_rule_group_id: 流量镜像筛选条件ID
        :type traffic_mirror_rule_group_id: str (optional)

        :param name: 流量镜像筛选条件的名称
        :type name: str (optional)

        :param description: 流量镜像筛选条件的描述
        :type description: str (optional)

        :param ingress_rules: 入向规则
        :type ingress_rules: List[TrafficMirrorRule] (optional)

        :param egress_rules: 出向规则
        :type egress_rules: List[TrafficMirrorRule] (optional)

        :param binded_mirror_session_ids: 筛选条件关联的流量镜像会话ID列表
        :type binded_mirror_session_ids: List[str] (optional)

        :param created_time: 流量镜像筛选条件创建时间
        :type created_time: str (optional)
        """
        super().__init__()
        self.traffic_mirror_rule_group_id = traffic_mirror_rule_group_id
        self.name = name
        self.description = description
        self.ingress_rules = ingress_rules
        self.egress_rules = egress_rules
        self.binded_mirror_session_ids = binded_mirror_session_ids
        self.created_time = created_time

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
        if self.traffic_mirror_rule_group_id is not None:
            result['trafficMirrorRuleGroupId'] = self.traffic_mirror_rule_group_id
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.ingress_rules is not None:
            result['ingressRules'] = [i.to_dict() for i in self.ingress_rules]
        if self.egress_rules is not None:
            result['egressRules'] = [i.to_dict() for i in self.egress_rules]
        if self.binded_mirror_session_ids is not None:
            result['bindedMirrorSessionIds'] = self.binded_mirror_session_ids
        if self.created_time is not None:
            result['createdTime'] = self.created_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TrafficMirrorRuleGroup

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('trafficMirrorRuleGroupId') is not None:
            self.traffic_mirror_rule_group_id = m.get('trafficMirrorRuleGroupId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('ingressRules') is not None:
            self.ingress_rules = [TrafficMirrorRule().from_dict(i) for i in m.get('ingressRules')]
        if m.get('egressRules') is not None:
            self.egress_rules = [TrafficMirrorRule().from_dict(i) for i in m.get('egressRules')]
        if m.get('bindedMirrorSessionIds') is not None:
            self.binded_mirror_session_ids = m.get('bindedMirrorSessionIds')
        if m.get('createdTime') is not None:
            self.created_time = m.get('createdTime')
        return self
