"""
Request entity for DescribeEvaluatorsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeEvaluatorsRequest(AbstractModel):
    """
    Request entity for DescribeEvaluatorsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        page_no,
        page_size,
        name=None,
        source=None,
        tag=None,
        granules=None,
        skill_ids=None,
        method=None,
        score_types=None,
        order_by=None,
        order=None,
    ):
        """
        Initialize DescribeEvaluatorsRequest request entity.

        :param name: 按名称进行搜索，部分匹配。
        :type name: str (optional)

        :param source: 来源。BUILTIN 表示预置，CUSTOM 表示自定义。
        :type source: str (optional)

        :param tag: 按评估方向（标签）搜索，精确匹配，取值来自2.6。
        :type tag: str (optional)

        :param granules: 按评估器支持粒度搜索，多值之间为「或」，可选项为 TRACE - 单轮对话 SESSION - 多轮会话。
        :type granules: List[str] (optional)

        :param skill_ids: 按挂载的skill搜索，多值之间为「或」，最多16个。
        :type skill_ids: List[str] (optional)

        :param method: method parameter
        :type method: str (optional)

        :param score_types: score_types parameter
        :type score_types: str (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param order: 排序方向为选填，可选项为 asc - 升序 desc - 降序（默认）。
        :type order: str (optional)

        :param page_no: 页码，从1开始计数。
        :type page_no: int (required)

        :param page_size: 每页数量，取值[1, 100]。
        :type page_size: int (required)
        """
        super().__init__()
        self.name = name
        self.source = source
        self.tag = tag
        self.granules = granules
        self.skill_ids = skill_ids
        self.method = method
        self.score_types = score_types
        self.order_by = order_by
        self.order = order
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
        if self.name is not None:
            result['name'] = self.name
        if self.source is not None:
            result['source'] = self.source
        if self.tag is not None:
            result['tag'] = self.tag
        if self.granules is not None:
            result['granules'] = self.granules
        if self.skill_ids is not None:
            result['skillIds'] = self.skill_ids
        if self.method is not None:
            result['method'] = self.method
        if self.score_types is not None:
            result['scoreTypes'] = self.score_types
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.order is not None:
            result['order'] = self.order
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
        :rtype: DescribeEvaluatorsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('tag') is not None:
            self.tag = m.get('tag')
        if m.get('granules') is not None:
            self.granules = m.get('granules')
        if m.get('skillIds') is not None:
            self.skill_ids = m.get('skillIds')
        if m.get('method') is not None:
            self.method = m.get('method')
        if m.get('scoreTypes') is not None:
            self.score_types = m.get('scoreTypes')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
