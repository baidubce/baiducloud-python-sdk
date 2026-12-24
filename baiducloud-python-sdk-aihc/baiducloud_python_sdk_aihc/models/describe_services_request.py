"""
Request entity for DescribeServicesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeServicesRequest(AbstractModel):
    """
    Request entity for DescribeServicesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, page_number=None, page_size=None, order_by=None, order=None, keyword=None, description=None):
        """
        Initialize DescribeServicesRequest request entity.

        :param page_number: page_number parameter
        :type page_number: int (optional)

        :param page_size: page_size parameter
        :type page_size: int (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param order: order parameter
        :type order: str (optional)

        :param keyword: keyword parameter
        :type keyword: str (optional)

        :param description: description parameter
        :type description: str (optional)
        """
        super().__init__()
        self.page_number = page_number
        self.page_size = page_size
        self.order_by = order_by
        self.order = order
        self.keyword = keyword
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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeServicesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')
        if m.get('description') is not None:
            self.description = m.get('description')
        return self
