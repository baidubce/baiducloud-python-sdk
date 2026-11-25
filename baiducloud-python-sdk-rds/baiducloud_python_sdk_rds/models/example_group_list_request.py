"""
Request entity for ExampleGroupListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExampleGroupListRequest(AbstractModel):
    """
    Request entity for ExampleGroupListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        manner,
        order=None,
        order_by=None,
        page_no=None,
        page_size=None,
        filter_map_str=None,
        days_to_expiration=None,
    ):
        """
        Initialize ExampleGroupListRequest request entity.

        :param manner: manner parameter
        :type manner: str (required)

        :param order: order parameter
        :type order: str (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param page_no: page_no parameter
        :type page_no: int (optional)

        :param page_size: page_size parameter
        :type page_size: int (optional)

        :param filter_map_str: filter_map_str parameter
        :type filter_map_str: str (optional)

        :param days_to_expiration: days_to_expiration parameter
        :type days_to_expiration: str (optional)
        """
        super().__init__()
        self.manner = manner
        self.order = order
        self.order_by = order_by
        self.page_no = page_no
        self.page_size = page_size
        self.filter_map_str = filter_map_str
        self.days_to_expiration = days_to_expiration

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
        :rtype: ExampleGroupListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('manner') is not None:
            self.manner = m.get('manner')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('filterMapStr') is not None:
            self.filter_map_str = m.get('filterMapStr')
        if m.get('daysToExpiration') is not None:
            self.days_to_expiration = m.get('daysToExpiration')
        return self
