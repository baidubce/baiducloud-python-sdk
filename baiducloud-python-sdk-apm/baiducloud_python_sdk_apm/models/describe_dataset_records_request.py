"""
Request entity for DescribeDatasetRecordsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeDatasetRecordsRequest(AbstractModel):
    """
    Request entity for DescribeDatasetRecordsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, query=None, limit=None, marker=None):
        """
        Initialize DescribeDatasetRecordsRequest request entity.

        :param id: 数据集 ID。
        :type id: str (required)

        :param query: BLS 检索表达式，例如 input:\"订单\"。支持中文分词。
        :type query: str (optional)

        :param limit: 每页数量，默认20，取值[1, 100]。
        :type limit: int (optional)

        :param marker: 翻页游标，首次请求可省略，后续请求原样传入上一页的 nextMarker。
        :type marker: str (optional)
        """
        super().__init__()
        self.id = id
        self.query = query
        self.limit = limit
        self.marker = marker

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
        if self.id is not None:
            result['id'] = self.id
        if self.query is not None:
            result['query'] = self.query
        if self.limit is not None:
            result['limit'] = self.limit
        if self.marker is not None:
            result['marker'] = self.marker
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeDatasetRecordsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('query') is not None:
            self.query = m.get('query')
        if m.get('limit') is not None:
            self.limit = m.get('limit')
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        return self
