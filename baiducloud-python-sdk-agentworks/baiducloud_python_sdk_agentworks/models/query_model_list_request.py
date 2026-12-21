"""
Request entity for QueryModelListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryModelListRequest(AbstractModel):
    """
    Request entity for QueryModelListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, source=None, model_name_prefix=None, page_no=None, page_size=None):
        """
        Initialize QueryModelListRequest request entity.

        :param source: 按来源过滤：STARPOINT 或 CUSTOM_ENDPOINT；非法值返回 400。
        :type source: str (optional)

        :param model_name_prefix: 模型名称最左前缀匹配。
        :type model_name_prefix: str (optional)

        :param page_no: 页码，默认 1；负数返回 400。
        :type page_no: int (optional)

        :param page_size: 每页条数，默认 20，上限 100；负数或超限返回 400。
        :type page_size: int (optional)
        """
        super().__init__()
        self.source = source
        self.model_name_prefix = model_name_prefix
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
        if self.source is not None:
            result['source'] = self.source
        if self.model_name_prefix is not None:
            result['modelNamePrefix'] = self.model_name_prefix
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
        :rtype: QueryModelListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('modelNamePrefix') is not None:
            self.model_name_prefix = m.get('modelNamePrefix')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
