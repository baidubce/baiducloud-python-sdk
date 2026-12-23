"""
Request entity for QueryResourceMonthBillRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryResourceMonthBillRequest(AbstractModel):
    """
    Request entity for QueryResourceMonthBillRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        product_type,
        month=None,
        begin_time=None,
        end_time=None,
        granularity=None,
        service_type=None,
        instance_id=None,
        query_account_id=None,
        show_controversial=None,
        display_system_unit=None,
        page_no=None,
        page_size=None,
    ):
        """
        Initialize QueryResourceMonthBillRequest request entity.

        :param month: month parameter
        :type month: str (optional)

        :param begin_time: begin_time parameter
        :type begin_time: str (optional)

        :param end_time: end_time parameter
        :type end_time: str (optional)

        :param granularity: granularity parameter
        :type granularity: str (optional)

        :param product_type: product_type parameter
        :type product_type: str (required)

        :param service_type: service_type parameter
        :type service_type: str (optional)

        :param instance_id: instance_id parameter
        :type instance_id: str (optional)

        :param query_account_id: query_account_id parameter
        :type query_account_id: str (optional)

        :param show_controversial: show_controversial parameter
        :type show_controversial: bool (optional)

        :param display_system_unit: display_system_unit parameter
        :type display_system_unit: str (optional)

        :param page_no: page_no parameter
        :type page_no: int (optional)

        :param page_size: page_size parameter
        :type page_size: int (optional)
        """
        super().__init__()
        self.month = month
        self.begin_time = begin_time
        self.end_time = end_time
        self.granularity = granularity
        self.product_type = product_type
        self.service_type = service_type
        self.instance_id = instance_id
        self.query_account_id = query_account_id
        self.show_controversial = show_controversial
        self.display_system_unit = display_system_unit
        self.page_no = page_no
        self.page_size = page_size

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
        :rtype: QueryResourceMonthBillRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('month') is not None:
            self.month = m.get('month')
        if m.get('beginTime') is not None:
            self.begin_time = m.get('beginTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('granularity') is not None:
            self.granularity = m.get('granularity')
        if m.get('productType') is not None:
            self.product_type = m.get('productType')
        if m.get('serviceType') is not None:
            self.service_type = m.get('serviceType')
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('queryAccountId') is not None:
            self.query_account_id = m.get('queryAccountId')
        if m.get('showControversial') is not None:
            self.show_controversial = m.get('showControversial')
        if m.get('displaySystemUnit') is not None:
            self.display_system_unit = m.get('displaySystemUnit')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
