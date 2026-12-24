"""
Request entity for CustomRuleListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CustomRuleListRequest(AbstractModel):
    """
    Request entity for CustomRuleListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, page_no, page_size, action=None, switch=None, subdomain=None, rule_id=None, rule_name=None):
        """
        Initialize CustomRuleListRequest request entity.

        :param page_no: page_no parameter
        :type page_no: int (required)

        :param page_size: page_size parameter
        :type page_size: int (required)

        :param action: action parameter
        :type action: str (optional)

        :param switch: switch parameter
        :type switch: int (optional)

        :param subdomain: subdomain parameter
        :type subdomain: List[str] (optional)

        :param rule_id: rule_id parameter
        :type rule_id: str (optional)

        :param rule_name: rule_name parameter
        :type rule_name: str (optional)
        """
        super().__init__()
        self.page_no = page_no
        self.page_size = page_size
        self.action = action
        self.switch = switch
        self.subdomain = subdomain
        self.rule_id = rule_id
        self.rule_name = rule_name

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
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.action is not None:
            result['action'] = self.action
        if self.switch is not None:
            result['switch'] = self.switch
        if self.subdomain is not None:
            result['subdomain'] = self.subdomain
        if self.rule_id is not None:
            result['ruleID'] = self.rule_id
        if self.rule_name is not None:
            result['ruleName'] = self.rule_name
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CustomRuleListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('switch') is not None:
            self.switch = m.get('switch')
        if m.get('subdomain') is not None:
            self.subdomain = m.get('subdomain')
        if m.get('ruleID') is not None:
            self.rule_id = m.get('ruleID')
        if m.get('ruleName') is not None:
            self.rule_name = m.get('ruleName')
        return self
