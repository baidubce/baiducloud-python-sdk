"""
Request entity for DomainListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DomainListRequest(AbstractModel):
    """
    Request entity for DomainListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        page_no,
        page_size,
        waf_type=None,
        instance_name=None,
        instance_id=None,
        subdomain=None,
        defense_switch=None,
        hc_status=None,
    ):
        """
        Initialize DomainListRequest request entity.

        :param page_no: page_no parameter
        :type page_no: int (required)

        :param page_size: page_size parameter
        :type page_size: int (required)

        :param waf_type: waf_type parameter
        :type waf_type: str (optional)

        :param instance_name: instance_name parameter
        :type instance_name: str (optional)

        :param instance_id: instance_id parameter
        :type instance_id: str (optional)

        :param subdomain: subdomain parameter
        :type subdomain: str (optional)

        :param defense_switch: 1=>开启 2=>关闭 0=>全部
        :type defense_switch: int (optional)

        :param hc_status: 1=>正常 2=>异常 3=>未配置
        :type hc_status: int (optional)
        """
        super().__init__()
        self.page_no = page_no
        self.page_size = page_size
        self.waf_type = waf_type
        self.instance_name = instance_name
        self.instance_id = instance_id
        self.subdomain = subdomain
        self.defense_switch = defense_switch
        self.hc_status = hc_status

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
        if self.waf_type is not None:
            result['wafType'] = self.waf_type
        if self.instance_name is not None:
            result['instanceName'] = self.instance_name
        if self.instance_id is not None:
            result['instanceID'] = self.instance_id
        if self.subdomain is not None:
            result['subdomain'] = self.subdomain
        if self.defense_switch is not None:
            result['defenseSwitch'] = self.defense_switch
        if self.hc_status is not None:
            result['hcStatus'] = self.hc_status
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DomainListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('wafType') is not None:
            self.waf_type = m.get('wafType')
        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')
        if m.get('instanceID') is not None:
            self.instance_id = m.get('instanceID')
        if m.get('subdomain') is not None:
            self.subdomain = m.get('subdomain')
        if m.get('defenseSwitch') is not None:
            self.defense_switch = m.get('defenseSwitch')
        if m.get('hcStatus') is not None:
            self.hc_status = m.get('hcStatus')
        return self
