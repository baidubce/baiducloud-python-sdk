"""
Request entity for DescribeGroupServicesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeGroupServicesRequest(AbstractModel):
    """
    Request entity for DescribeGroupServicesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, description=None, page_number=None, page_size=None, keyword=None, order_by=None, order=None):
        """
        Initialize DescribeGroupServicesRequest request entity.

        :param description: description parameter
        :type description: str (optional)

        :param page_number: 页码，默认 1，必须大于等于 1
        :type page_number: int (optional)

        :param page_size: 每页条数，默认 10，必须大于等于 1
        :type page_size: int (optional)

        :param keyword: 按服务组名称模糊过滤
        :type keyword: str (optional)

        :param order_by: 排序字段，目前只支持 `createdAt`
        :type order_by: str (optional)

        :param order: 排序方式，`asc` 或 `desc`。必须和 `orderBy` 同时填写或同时不填
        :type order: str (optional)
        """
        super().__init__()
        self.description = description
        self.page_number = page_number
        self.page_size = page_size
        self.keyword = keyword
        self.order_by = order_by
        self.order = order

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
        if self.page_number is not None:
            result['pageNumber'] = self.page_number
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.keyword is not None:
            result['keyword'] = self.keyword
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.order is not None:
            result['order'] = self.order
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeGroupServicesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        return self
