"""
Request entity for DescribeServiceChangelogsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeServiceChangelogsRequest(AbstractModel):
    """
    Request entity for DescribeServiceChangelogsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, service_id, change_type=None, order=None, order_by=None, page_number=None, page_size=None):
        """
        Initialize DescribeServiceChangelogsRequest request entity.

        :param service_id: service_id parameter
        :type service_id: str (required)

        :param change_type: change_type parameter
        :type change_type: int (optional)

        :param order: order parameter
        :type order: str (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param page_number: page_number parameter
        :type page_number: int (optional)

        :param page_size: page_size parameter
        :type page_size: int (optional)
        """
        super().__init__()
        self.service_id = service_id
        self.change_type = change_type
        self.order = order
        self.order_by = order_by
        self.page_number = page_number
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
        :rtype: DescribeServiceChangelogsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('changeType') is not None:
            self.change_type = m.get('changeType')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
