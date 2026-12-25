"""
Request entity for ListSecretsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_kms.models.secret_filter import SecretFilter


class ListSecretsRequest(AbstractModel):
    """
    Request entity for ListSecretsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, page_no, page_size, filters=None):
        """
        Initialize ListSecretsRequest request entity.

        :param page_no: 页码，大于 0。
        :type page_no: int (required)

        :param page_size: 每页条数，1–100。
        :type page_size: int (required)

        :param filters: 过滤条件列表。
        :type filters: List[SecretFilter] (optional)
        """
        super().__init__()
        self.page_no = page_no
        self.page_size = page_size
        self.filters = filters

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
        if self.filters is not None:
            result['filters'] = [i.to_dict() for i in self.filters]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListSecretsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('filters') is not None:
            self.filters = [SecretFilter().from_dict(i) for i in m.get('filters')]
        return self
