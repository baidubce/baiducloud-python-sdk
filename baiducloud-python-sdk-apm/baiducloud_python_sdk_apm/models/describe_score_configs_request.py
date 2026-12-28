"""
Request entity for DescribeScoreConfigsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeScoreConfigsRequest(AbstractModel):
    """
    Request entity for DescribeScoreConfigsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        page_no,
        page_size,
        source=None,
        state=None,
        data_type=None,
        name=None,
        keyword=None,
        order_by=None,
        order=None,
    ):
        """
        Initialize DescribeScoreConfigsRequest request entity.

        :param source: 配置来源。BUILTIN（系统预置）、CUSTOM（自定义）。省略时包含两种来源。
        :type source: str (optional)

        :param state: 按状态筛选。ACTIVE（正常）、ARCHIVED（已归档），默认 ACTIVE。
        :type state: str (optional)

        :param data_type: 评分类型。enum 为枚举，number 为数值，boolean 为布尔，text 为文本。
        :type data_type: str (optional)

        :param name: 评分项列表按名称部分匹配。
        :type name: str (optional)

        :param keyword: 队列选项搜索，名称或描述包含关键词即命中。与 name 同传时须同时满足。
        :type keyword: str (optional)

        :param order_by: 按配置更新时间排序时传 updatedTimestamp。不传排序参数时按创建顺序倒序，新建项在最前。
        :type order_by: str (optional)

        :param order: asc 升序，desc 降序（默认）。单传 order 时按更新时间排序。
        :type order: str (optional)

        :param page_no: 页码，从1开始计数。
        :type page_no: int (required)

        :param page_size: 每页数量，取值[1, 100]。
        :type page_size: int (required)
        """
        super().__init__()
        self.source = source
        self.state = state
        self.data_type = data_type
        self.name = name
        self.keyword = keyword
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
        if self.source is not None:
            result['source'] = self.source
        if self.state is not None:
            result['state'] = self.state
        if self.data_type is not None:
            result['dataType'] = self.data_type
        if self.name is not None:
            result['name'] = self.name
        if self.keyword is not None:
            result['keyword'] = self.keyword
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
        :rtype: DescribeScoreConfigsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('dataType') is not None:
            self.data_type = m.get('dataType')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
