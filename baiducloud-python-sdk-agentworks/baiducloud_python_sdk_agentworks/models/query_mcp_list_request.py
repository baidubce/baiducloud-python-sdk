"""
Request entity for QueryMcpListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryMcpListRequest(AbstractModel):
    """
    Request entity for QueryMcpListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name_prefix=None, server_type=None, page_no=None, page_size=None):
        """
        Initialize QueryMcpListRequest request entity.

        :param name_prefix: 名称最左前缀匹配。
        :type name_prefix: str (optional)

        :param server_type: 按类型过滤：REMOTE 或 LOCAL。
        :type server_type: str (optional)

        :param page_no: 页码，默认 1；负数返回 400。
        :type page_no: int (optional)

        :param page_size: 每页条数，默认 20，上限 100；负数或超限返回 400。
        :type page_size: int (optional)
        """
        super().__init__()
        self.name_prefix = name_prefix
        self.server_type = server_type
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
        if self.name_prefix is not None:
            result['namePrefix'] = self.name_prefix
        if self.server_type is not None:
            result['serverType'] = self.server_type
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryMcpListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('namePrefix') is not None:
            self.name_prefix = m.get('namePrefix')
        if m.get('serverType') is not None:
            self.server_type = m.get('serverType')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
