"""
Request entity for QueryCostShareBillRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryCostShareBillRequest(AbstractModel):
    """
    Request entity for QueryCostShareBillRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        month=None,
        start_day=None,
        end_day=None,
        query_account_id=None,
        product_type=None,
        service_type=None,
        show_deduct_price=None,
        show_controversial=None,
        display_system_unit=None,
        page_no=None,
        page_size=None,
    ):
        """
        Initialize QueryCostShareBillRequest request entity.

        :param month: month parameter
        :type month: str (optional)

        :param start_day: start_day parameter
        :type start_day: str (optional)

        :param end_day: end_day parameter
        :type end_day: str (optional)

        :param query_account_id: query_account_id parameter
        :type query_account_id: str (optional)

        :param product_type: product_type parameter
        :type product_type: str (optional)

        :param service_type: service_type parameter
        :type service_type: str (optional)

        :param show_deduct_price: show_deduct_price parameter
        :type show_deduct_price: bool (optional)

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
        self.start_day = start_day
        self.end_day = end_day
        self.query_account_id = query_account_id
        self.product_type = product_type
        self.service_type = service_type
        self.show_deduct_price = show_deduct_price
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
        :rtype: QueryCostShareBillRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('month') is not None:
            self.month = m.get('month')
        if m.get('startDay') is not None:
            self.start_day = m.get('startDay')
        if m.get('endDay') is not None:
            self.end_day = m.get('endDay')
        if m.get('queryAccountId') is not None:
            self.query_account_id = m.get('queryAccountId')
        if m.get('productType') is not None:
            self.product_type = m.get('productType')
        if m.get('serviceType') is not None:
            self.service_type = m.get('serviceType')
        if m.get('showDeductPrice') is not None:
            self.show_deduct_price = m.get('showDeductPrice')
        if m.get('showControversial') is not None:
            self.show_controversial = m.get('showControversial')
        if m.get('displaySystemUnit') is not None:
            self.display_system_unit = m.get('displaySystemUnit')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
