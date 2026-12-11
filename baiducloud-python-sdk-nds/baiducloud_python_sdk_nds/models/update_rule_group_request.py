"""
Request entity for UpdateRuleGroupRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UpdateRuleGroupRequest(AbstractModel):
    """
    Request entity for UpdateRuleGroupRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, traffic_mirror_rule_group_id, action, client_token=None, name=None, description=None):
        """
        Initialize UpdateRuleGroupRequest request entity.

        :param traffic_mirror_rule_group_id: traffic_mirror_rule_group_id parameter
        :type traffic_mirror_rule_group_id: str (required)

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param action: action parameter
        :type action: str (required)

        :param name: 流量镜像筛选条件的名称，限制：大小写字母、数字，中文以及-_/.特殊字符，必须以字母、中文开头，长度1-65
        :type name: str (optional)

        :param description: 流量镜像筛选条件的描述，长度1-200
        :type description: str (optional)
        """
        super().__init__()
        self.traffic_mirror_rule_group_id = traffic_mirror_rule_group_id
        self.client_token = client_token
        self.action = action
        self.name = name
        self.description = description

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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateRuleGroupRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('trafficMirrorRuleGroupId') is not None:
            self.traffic_mirror_rule_group_id = m.get('trafficMirrorRuleGroupId')
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        return self
