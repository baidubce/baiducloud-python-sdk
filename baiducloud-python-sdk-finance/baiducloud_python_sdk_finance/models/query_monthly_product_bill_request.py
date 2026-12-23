"""
Request entity for QueryMonthlyProductBillRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryMonthlyProductBillRequest(AbstractModel):
    """
    Request entity for QueryMonthlyProductBillRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        bill_month=None,
        start_day=None,
        end_day=None,
        service_type=None,
        product_type=None,
        query_account_id=None,
    ):
        """
        Initialize QueryMonthlyProductBillRequest request entity.

        :param bill_month: bill_month parameter
        :type bill_month: str (optional)

        :param start_day: start_day parameter
        :type start_day: str (optional)

        :param end_day: end_day parameter
        :type end_day: str (optional)

        :param service_type: service_type parameter
        :type service_type: str (optional)

        :param product_type: product_type parameter
        :type product_type: str (optional)

        :param query_account_id: query_account_id parameter
        :type query_account_id: str (optional)
        """
        super().__init__()
        self.bill_month = bill_month
        self.start_day = start_day
        self.end_day = end_day
        self.service_type = service_type
        self.product_type = product_type
        self.query_account_id = query_account_id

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
        :rtype: QueryMonthlyProductBillRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('billMonth') is not None:
            self.bill_month = m.get('billMonth')
        if m.get('startDay') is not None:
            self.start_day = m.get('startDay')
        if m.get('endDay') is not None:
            self.end_day = m.get('endDay')
        if m.get('serviceType') is not None:
            self.service_type = m.get('serviceType')
        if m.get('productType') is not None:
            self.product_type = m.get('productType')
        if m.get('queryAccountId') is not None:
            self.query_account_id = m.get('queryAccountId')
        return self
