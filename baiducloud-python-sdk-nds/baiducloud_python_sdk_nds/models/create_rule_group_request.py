"""
Request entity for CreateRuleGroupRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_nds.models.traffic_mirror_rule import TrafficMirrorRule


class CreateRuleGroupRequest(AbstractModel):
    """
    Request entity for CreateRuleGroupRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, client_token=None, description=None, rules=None):
        """
        Initialize CreateRuleGroupRequest request entity.

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param name: 流量镜像筛选条件的名称，限制：大小写字母、数字，中文以及-_/.特殊字符，必须以字母、中文开头，长度1-65
        :type name: str (required)

        :param description: 流量镜像筛选条件的描述，长度1-200
        :type description: str (optional)

        :param rules: 流量镜像筛选条件规则，列表长度不超过10
        :type rules: List[TrafficMirrorRule] (optional)
        """
        super().__init__()
        self.client_token = client_token
        self.name = name
        self.description = description
        self.rules = rules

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
        if self.rules is not None:
            result['rules'] = [i.to_dict() for i in self.rules]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateRuleGroupRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('rules') is not None:
            self.rules = [TrafficMirrorRule().from_dict(i) for i in m.get('rules')]
        return self
