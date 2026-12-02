"""
ListPipelineResult information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.pipeline import Pipeline


class ListPipelineResult(AbstractModel):
    """
    ListPipelineResult
    """

    def __init__(self, pipelines=None, order=None, order_by=None, page_no=None, page_size=None, total_count=None):
        """
        Initialize ListPipelineResult instance.

        :param pipelines: 当前页的加工任务。没有匹配结果时不返回该字段
        :type pipelines: List[Pipeline] (optional)

        :param order: 实际使用的排序方向，`asc` 或 `desc`
        :type order: str (optional)

        :param order_by: 实际使用的排序字段，`createdTime`、`updatedTime` 或 `name`
        :type order_by: str (optional)

        :param page_no: 实际使用的页码，从 1 开始。不传或小于等于 0 时为 1
        :type page_no: int (optional)

        :param page_size: 实际使用的每页条数。不传或小于等于 0 时为 10
        :type page_size: int (optional)

        :param total_count: 过滤并鉴权后的任务总数，不是当前页条数
        :type total_count: int (optional)
        """
        super().__init__()
        self.pipelines = pipelines
        self.order = order
        self.order_by = order_by
        self.page_no = page_no
        self.page_size = page_size
        self.total_count = total_count

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.pipelines is not None:
            result['pipelines'] = [i.to_dict() for i in self.pipelines]
        if self.order is not None:
            result['order'] = self.order
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListPipelineResult

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pipelines') is not None:
            self.pipelines = [Pipeline().from_dict(i) for i in m.get('pipelines')]
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self
