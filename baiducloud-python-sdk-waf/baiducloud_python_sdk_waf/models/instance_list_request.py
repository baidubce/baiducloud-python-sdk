"""
Request entity for InstanceListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InstanceListRequest(AbstractModel):
    """
    Request entity for InstanceListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        domain=None,
        page_no=None,
        page_size=None,
        status=None,
        instance_name=None,
        instance_id=None,
        waf_type=None,
    ):
        """
        Initialize InstanceListRequest request entity.

        :param domain: domain parameter
        :type domain: str (optional)

        :param page_no: page_no parameter
        :type page_no: str (optional)

        :param page_size: page_size parameter
        :type page_size: str (optional)

        :param status: status parameter
        :type status: int (optional)

        :param instance_name: instance_name parameter
        :type instance_name: str (optional)

        :param instance_id: instance_id parameter
        :type instance_id: str (optional)

        :param waf_type: waf_type parameter
        :type waf_type: str (optional)
        """
        super().__init__()
        self.domain = domain
        self.page_no = page_no
        self.page_size = page_size
        self.status = status
        self.instance_name = instance_name
        self.instance_id = instance_id
        self.waf_type = waf_type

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InstanceListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('domain') is not None:
            self.domain = m.get('domain')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('wafType') is not None:
            self.waf_type = m.get('wafType')
        return self
