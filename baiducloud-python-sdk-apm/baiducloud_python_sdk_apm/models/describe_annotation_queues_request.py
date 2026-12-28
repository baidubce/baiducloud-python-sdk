"""
Request entity for DescribeAnnotationQueuesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeAnnotationQueuesRequest(AbstractModel):
    """
    Request entity for DescribeAnnotationQueuesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, page_no, page_size, queue_id=None, name=None, score_config_ids=None, order_by=None, order=None):
        """
        Initialize DescribeAnnotationQueuesRequest request entity.

        :param queue_id: 按队列 ID 精确筛选。
        :type queue_id: str (optional)

        :param name: 按队列名称部分匹配。省略或传空字符串时不限名称，与队列 ID、评分项筛选同时生效。
        :type name: str (optional)

        :param score_config_ids: 队列绑定任意一个所选评分项即命中。省略或传 [] 不限评分项。
        :type score_config_ids: List[str] (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param order: asc 升序，desc 降序（默认）。同值按 queueId 升序，排序后分页。
        :type order: str (optional)

        :param page_no: 页码，从1开始计数。
        :type page_no: int (required)

        :param page_size: 每页数量，取值[1, 100]。
        :type page_size: int (required)
        """
        super().__init__()
        self.queue_id = queue_id
        self.name = name
        self.score_config_ids = score_config_ids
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
        if self.queue_id is not None:
            result['queueId'] = self.queue_id
        if self.name is not None:
            result['name'] = self.name
        if self.score_config_ids is not None:
            result['scoreConfigIds'] = self.score_config_ids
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
        :rtype: DescribeAnnotationQueuesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('queueId') is not None:
            self.queue_id = m.get('queueId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('scoreConfigIds') is not None:
            self.score_config_ids = m.get('scoreConfigIds')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
